#!/usr/bin/env python3
"""
Spectral Python Web Demo - Production Version
A Flask web application to demonstrate hyperspectral image processing capabilities
"""

import os
import io
import base64
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, jsonify, send_file
import spectral
import tempfile

app = Flask(__name__)

# Production configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-this')
app.config['DEBUG'] = False

# Configure matplotlib for web display
plt.style.use('default')
matplotlib.rcParams['figure.figsize'] = (10, 6)
matplotlib.rcParams['font.size'] = 10

def create_sample_hyperspectral_data():
    """Create a sample hyperspectral dataset for demonstration"""
    # Create a simple 3-band hyperspectral image (RGB-like)
    height, width = 100, 100
    bands = 50  # 50 spectral bands
    
    # Create synthetic hyperspectral data
    data = np.zeros((height, width, bands))
    
    # Add some spatial patterns
    for i in range(height):
        for j in range(width):
            # Create spectral signature based on position
            spectral_signature = np.sin(np.linspace(0, 4*np.pi, bands)) * 0.5 + 0.5
            spectral_signature += np.random.normal(0, 0.1, bands)  # Add noise
            data[i, j, :] = spectral_signature
    
    # Add some distinct regions
    # Region 1: Different spectral signature
    data[20:40, 20:40, :] = np.sin(np.linspace(0, 6*np.pi, bands)) * 0.3 + 0.7
    
    # Region 2: Another spectral signature
    data[60:80, 60:80, :] = np.cos(np.linspace(0, 8*np.pi, bands)) * 0.4 + 0.6
    
    return data

def plot_to_base64():
    """Convert current matplotlib plot to base64 string"""
    img = io.BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight', dpi=150)
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    return plot_url

@app.route('/')
def index():
    """Main page with demo interface"""
    return render_template('index.html')

@app.route('/api/sample_data')
def get_sample_data():
    """Generate and return sample hyperspectral data info"""
    try:
        data = create_sample_hyperspectral_data()
        
        # Get basic statistics
        info = {
            'shape': data.shape,
            'dtype': str(data.dtype),
            'min_value': float(np.min(data)),
            'max_value': float(np.max(data)),
            'mean_value': float(np.mean(data)),
            'std_value': float(np.std(data))
        }
        
        return jsonify({'success': True, 'data': info})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/spectral_analysis')
def spectral_analysis():
    """Perform basic spectral analysis"""
    try:
        data = create_sample_hyperspectral_data()
        
        # Create plots
        plots = {}
        
        # 1. RGB composite (using bands 10, 25, 40)
        plt.figure(figsize=(8, 6))
        rgb_data = data[:, :, [10, 25, 40]]
        rgb_data = (rgb_data - np.min(rgb_data)) / (np.max(rgb_data) - np.min(rgb_data))
        plt.imshow(rgb_data)
        plt.title('RGB Composite (Bands 10, 25, 40)')
        plt.colorbar()
        plots['rgb_composite'] = plot_to_base64()
        
        # 2. Spectral signature of center pixel
        plt.figure(figsize=(8, 6))
        center_pixel = data[50, 50, :]
        wavelengths = np.linspace(400, 2500, data.shape[2])  # nm
        plt.plot(wavelengths, center_pixel)
        plt.title('Spectral Signature (Center Pixel)')
        plt.xlabel('Wavelength (nm)')
        plt.ylabel('Reflectance')
        plt.grid(True)
        plots['spectral_signature'] = plot_to_base64()
        
        # 3. Principal Component Analysis
        plt.figure(figsize=(8, 6))
        # Reshape data for PCA
        reshaped_data = data.reshape(-1, data.shape[2])
        # Simple PCA using covariance matrix
        cov_matrix = np.cov(reshaped_data.T)
        eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)
        # Sort by eigenvalues
        sorted_indices = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[sorted_indices]
        eigenvectors = eigenvectors[:, sorted_indices]
        
        # Project data onto first 3 principal components
        pca_data = reshaped_data @ eigenvectors[:, :3]
        pca_image = pca_data.reshape(data.shape[0], data.shape[1], 3)
        
        # Normalize for display
        pca_image = (pca_image - np.min(pca_image)) / (np.max(pca_image) - np.min(pca_image))
        plt.imshow(pca_image)
        plt.title('PCA Components (First 3)')
        plt.colorbar()
        plots['pca'] = plot_to_base64()
        
        # 4. Spectral statistics
        plt.figure(figsize=(8, 6))
        mean_spectrum = np.mean(data, axis=(0, 1))
        std_spectrum = np.std(data, axis=(0, 1))
        plt.plot(wavelengths, mean_spectrum, 'b-', label='Mean')
        plt.fill_between(wavelengths, mean_spectrum - std_spectrum, 
                        mean_spectrum + std_spectrum, alpha=0.3, color='blue')
        plt.title('Spectral Statistics')
        plt.xlabel('Wavelength (nm)')
        plt.ylabel('Reflectance')
        plt.legend()
        plt.grid(True)
        plots['spectral_stats'] = plot_to_base64()
        
        return jsonify({'success': True, 'plots': plots})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/classification')
def classification_demo():
    """Demonstrate basic classification"""
    try:
        data = create_sample_hyperspectral_data()
        
        # Create ground truth labels
        labels = np.zeros((data.shape[0], data.shape[1]), dtype=int)
        
        # Define regions
        labels[20:40, 20:40] = 1  # Region 1
        labels[60:80, 60:80] = 2  # Region 2
        
        # Simple classification using spectral angle mapper
        plots = {}
        
        # 1. Ground truth
        plt.figure(figsize=(8, 6))
        plt.imshow(labels, cmap='tab10')
        plt.title('Ground Truth Labels')
        plt.colorbar()
        plots['ground_truth'] = plot_to_base64()
        
        # 2. Simple classification using spectral angle
        plt.figure(figsize=(8, 6))
        
        # Get reference spectra for each class
        ref_spectra = []
        for class_id in [0, 1, 2]:
            mask = labels == class_id
            if np.any(mask):
                ref_spectra.append(np.mean(data[mask], axis=0))
        
        # Classify using spectral angle
        classified = np.zeros_like(labels)
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                pixel_spectrum = data[i, j, :]
                min_angle = float('inf')
                best_class = 0
                
                for class_id, ref_spectrum in enumerate(ref_spectra):
                    # Calculate spectral angle
                    dot_product = np.dot(pixel_spectrum, ref_spectrum)
                    norm_pixel = np.linalg.norm(pixel_spectrum)
                    norm_ref = np.linalg.norm(ref_spectrum)
                    
                    if norm_pixel > 0 and norm_ref > 0:
                        cos_angle = dot_product / (norm_pixel * norm_ref)
                        cos_angle = np.clip(cos_angle, -1, 1)
                        angle = np.arccos(cos_angle)
                        
                        if angle < min_angle:
                            min_angle = angle
                            best_class = class_id
                
                classified[i, j] = best_class
        
        plt.imshow(classified, cmap='tab10')
        plt.title('Spectral Angle Classification')
        plt.colorbar()
        plots['classification'] = plot_to_base64()
        
        return jsonify({'success': True, 'plots': plots})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/feature_extraction')
def feature_extraction():
    """Demonstrate feature extraction"""
    try:
        data = create_sample_hyperspectral_data()
        
        plots = {}
        
        # 1. NDVI-like index (using bands 10 and 40)
        plt.figure(figsize=(8, 6))
        band1 = data[:, :, 10]
        band2 = data[:, :, 40]
        ndvi = (band2 - band1) / (band2 + band1 + 1e-8)
        plt.imshow(ndvi, cmap='RdYlGn')
        plt.title('NDVI-like Index')
        plt.colorbar()
        plots['ndvi'] = plot_to_base64()
        
        # 2. Spectral indices
        plt.figure(figsize=(12, 8))
        
        # Create multiple spectral indices
        indices = {}
        band_pairs = [(5, 15), (10, 25), (20, 35), (30, 45)]
        
        for i, (b1, b2) in enumerate(band_pairs):
            index = (data[:, :, b2] - data[:, :, b1]) / (data[:, :, b2] + data[:, :, b1] + 1e-8)
            indices[f'Index_{b1}_{b2}'] = index
        
        # Plot all indices
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        axes = axes.flatten()
        
        for i, (name, index) in enumerate(indices.items()):
            im = axes[i].imshow(index, cmap='viridis')
            axes[i].set_title(name)
            plt.colorbar(im, ax=axes[i])
        
        plt.tight_layout()
        plots['spectral_indices'] = plot_to_base64()
        
        return jsonify({'success': True, 'plots': plots})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/health')
def health_check():
    """Health check endpoint for deployment"""
    return jsonify({'status': 'healthy', 'service': 'spectral-python-demo'})

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    
    # Create the HTML template
    html_template = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spectral Python Web Demo</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .content {
            padding: 30px;
        }
        
        .demo-section {
            margin-bottom: 40px;
            background: #f8f9fa;
            border-radius: 10px;
            padding: 25px;
            border-left: 5px solid #3498db;
        }
        
        .demo-section h2 {
            color: #2c3e50;
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        .button-group {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            margin-bottom: 20px;
        }
        
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
            color: white;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(52, 152, 219, 0.4);
        }
        
        .btn-success {
            background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
            color: white;
        }
        
        .btn-success:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(39, 174, 96, 0.4);
        }
        
        .btn-warning {
            background: linear-gradient(135deg, #f39c12 0%, #e67e22 100%);
            color: white;
        }
        
        .btn-warning:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(243, 156, 18, 0.4);
        }
        
        .btn-info {
            background: linear-gradient(135deg, #17a2b8 0%, #138496 100%);
            color: white;
        }
        
        .btn-info:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(23, 162, 184, 0.4);
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 20px;
            color: #666;
        }
        
        .loading::after {
            content: '';
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #3498db;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin-left: 10px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .results {
            margin-top: 20px;
        }
        
        .plot-container {
            background: white;
            border-radius: 8px;
            padding: 15px;
            margin: 15px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        
        .plot-container img {
            max-width: 100%;
            height: auto;
            border-radius: 5px;
        }
        
        .info-box {
            background: #e8f4fd;
            border: 1px solid #bee5eb;
            border-radius: 8px;
            padding: 15px;
            margin: 15px 0;
        }
        
        .error {
            background: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
            border-radius: 8px;
            padding: 15px;
            margin: 15px 0;
        }
        
        .success {
            background: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
            border-radius: 8px;
            padding: 15px;
            margin: 15px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌿 Spectral Python Web Demo</h1>
            <p>Interactive Hyperspectral Image Processing</p>
        </div>
        
        <div class="content">
            <div class="demo-section">
                <h2>📊 Data Information</h2>
                <p>Get information about the sample hyperspectral dataset.</p>
                <div class="button-group">
                    <button class="btn btn-primary" onclick="getSampleData()">Get Sample Data Info</button>
                </div>
                <div id="data-info" class="results"></div>
            </div>
            
            <div class="demo-section">
                <h2>🔬 Spectral Analysis</h2>
                <p>Perform basic spectral analysis including RGB composite, spectral signatures, PCA, and statistics.</p>
                <div class="button-group">
                    <button class="btn btn-success" onclick="performSpectralAnalysis()">Run Spectral Analysis</button>
                </div>
                <div id="spectral-results" class="results"></div>
            </div>
            
            <div class="demo-section">
                <h2>🏷️ Classification</h2>
                <p>Demonstrate hyperspectral classification using spectral angle mapper.</p>
                <div class="button-group">
                    <button class="btn btn-warning" onclick="performClassification()">Run Classification</button>
                </div>
                <div id="classification-results" class="results"></div>
            </div>
            
            <div class="demo-section">
                <h2>🔍 Feature Extraction</h2>
                <p>Extract spectral features and indices from hyperspectral data.</p>
                <div class="button-group">
                    <button class="btn btn-info" onclick="performFeatureExtraction()">Extract Features</button>
                </div>
                <div id="feature-results" class="results"></div>
            </div>
        </div>
    </div>

    <script>
        function showLoading(elementId) {
            const element = document.getElementById(elementId);
            element.innerHTML = '<div class="loading">Processing...</div>';
        }
        
        function showError(elementId, message) {
            const element = document.getElementById(elementId);
            element.innerHTML = `<div class="error">Error: ${message}</div>`;
        }
        
        function showSuccess(elementId, message) {
            const element = document.getElementById(elementId);
            element.innerHTML = `<div class="success">${message}</div>`;
        }
        
        async function getSampleData() {
            showLoading('data-info');
            
            try {
                const response = await fetch('/api/sample_data');
                const data = await response.json();
                
                if (data.success) {
                    const info = data.data;
                    document.getElementById('data-info').innerHTML = `
                        <div class="info-box">
                            <h3>Sample Hyperspectral Data Information:</h3>
                            <ul>
                                <li><strong>Shape:</strong> ${info.shape.join(' × ')}</li>
                                <li><strong>Data Type:</strong> ${info.dtype}</li>
                                <li><strong>Min Value:</strong> ${info.min_value.toFixed(4)}</li>
                                <li><strong>Max Value:</strong> ${info.max_value.toFixed(4)}</li>
                                <li><strong>Mean Value:</strong> ${info.mean_value.toFixed(4)}</li>
                                <li><strong>Standard Deviation:</strong> ${info.std_value.toFixed(4)}</li>
                            </ul>
                        </div>
                    `;
                } else {
                    showError('data-info', data.error);
                }
            } catch (error) {
                showError('data-info', error.message);
            }
        }
        
        async function performSpectralAnalysis() {
            showLoading('spectral-results');
            
            try {
                const response = await fetch('/api/spectral_analysis');
                const data = await response.json();
                
                if (data.success) {
                    const plots = data.plots;
                    let html = '<h3>Spectral Analysis Results:</h3>';
                    
                    for (const [name, plotData] of Object.entries(plots)) {
                        const displayName = name.replace(/_/g, ' ').replace(/\\b\\w/g, l => l.toUpperCase());
                        html += `
                            <div class="plot-container">
                                <h4>${displayName}</h4>
                                <img src="data:image/png;base64,${plotData}" alt="${displayName}">
                            </div>
                        `;
                    }
                    
                    document.getElementById('spectral-results').innerHTML = html;
                } else {
                    showError('spectral-results', data.error);
                }
            } catch (error) {
                showError('spectral-results', error.message);
            }
        }
        
        async function performClassification() {
            showLoading('classification-results');
            
            try {
                const response = await fetch('/api/classification');
                const data = await response.json();
                
                if (data.success) {
                    const plots = data.plots;
                    let html = '<h3>Classification Results:</h3>';
                    
                    for (const [name, plotData] of Object.entries(plots)) {
                        const displayName = name.replace(/_/g, ' ').replace(/\\b\\w/g, l => l.toUpperCase());
                        html += `
                            <div class="plot-container">
                                <h4>${displayName}</h4>
                                <img src="data:image/png;base64,${plotData}" alt="${displayName}">
                            </div>
                        `;
                    }
                    
                    document.getElementById('classification-results').innerHTML = html;
                } else {
                    showError('classification-results', data.error);
                }
            } catch (error) {
                showError('classification-results', error.message);
            }
        }
        
        async function performFeatureExtraction() {
            showLoading('feature-results');
            
            try {
                const response = await fetch('/api/feature_extraction');
                const data = await response.json();
                
                if (data.success) {
                    const plots = data.plots;
                    let html = '<h3>Feature Extraction Results:</h3>';
                    
                    for (const [name, plotData] of Object.entries(plots)) {
                        const displayName = name.replace(/_/g, ' ').replace(/\\b\\w/g, l => l.toUpperCase());
                        html += `
                            <div class="plot-container">
                                <h4>${displayName}</h4>
                                <img src="data:image/png;base64,${plotData}" alt="${displayName}">
                            </div>
                        `;
                    }
                    
                    document.getElementById('feature-results').innerHTML = html;
                } else {
                    showError('feature-results', data.error);
                }
            } catch (error) {
                showError('feature-results', error.message);
            }
        }
    </script>
</body>
</html>
'''
    
    # Write the HTML template
    with open('templates/index.html', 'w') as f:
        f.write(html_template)
    
    # Get port from environment or use default
    port = int(os.environ.get('PORT', 8080))
    
    print("🌿 Spectral Python Web Demo - Production Ready")
    print("=" * 50)
    print(f"Starting web server on port {port}...")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=port) 