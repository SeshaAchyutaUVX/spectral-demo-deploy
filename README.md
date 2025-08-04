# 🌿 Spectral Python Web Demo

An interactive web application demonstrating hyperspectral image processing capabilities using Spectral Python (SPy).

## 🚀 Live Demo

Visit the live demo: [Your Domain Here]

## 📖 About

This web application showcases the power of Spectral Python for processing hyperspectral image data. It provides an interactive interface for:

- **Data Information**: View basic statistics of hyperspectral datasets
- **Spectral Analysis**: RGB composites, spectral signatures, PCA, and statistics
- **Classification**: Spectral angle mapper classification
- **Feature Extraction**: NDVI-like indices and spectral features

## ✨ Features

- 🎨 **Modern UI**: Beautiful, responsive design with gradient backgrounds
- 📊 **Interactive Plots**: Real-time generation of spectral analysis plots
- 🔬 **Multiple Analyses**: RGB composites, PCA, spectral signatures, classification
- 📱 **Mobile Friendly**: Responsive design that works on all devices
- ⚡ **Fast Processing**: Optimized for quick spectral computations
- 🔒 **Production Ready**: Secure, scalable deployment configuration

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **Spectral Processing**: Spectral Python (SPy)
- **Data Processing**: NumPy
- **Visualization**: Matplotlib
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Deployment**: Gunicorn WSGI server

## 🚀 Quick Start

### Local Development

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd spectral-web-demo
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser**: http://localhost:8080

### Production Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

## 📁 Project Structure

```
spectral-web-demo/
├── app.py              # Main Flask application
├── wsgi.py             # WSGI entry point for production
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku/Railway configuration
├── templates/         # HTML templates
│   └── index.html     # Main web interface
├── DEPLOYMENT.md      # Deployment guide
└── README.md          # This file
```

## 🔬 API Endpoints

### Data Information
- **GET** `/api/sample_data`
- Returns basic statistics of the sample hyperspectral dataset

### Spectral Analysis
- **GET** `/api/spectral_analysis`
- Returns multiple plots: RGB composite, spectral signature, PCA, statistics

### Classification
- **GET** `/api/classification`
- Returns ground truth and classification results using spectral angle mapper

### Feature Extraction
- **GET** `/api/feature_extraction`
- Returns NDVI-like indices and spectral features

### Health Check
- **GET** `/health`
- Returns application health status

## 🎯 Use Cases

This demo is perfect for:

- **Education**: Teaching hyperspectral image processing concepts
- **Research**: Quick prototyping of spectral analysis workflows
- **Demonstration**: Showcasing spectral processing capabilities
- **Learning**: Understanding spectral signatures and classification

## 🔧 Customization

### Adding New Analyses

1. Create a new route in `app.py`
2. Add the corresponding JavaScript function in the template
3. Update the UI to include the new analysis option

### Modifying the UI

The interface is built with modern CSS and can be easily customized by modifying the styles in the HTML template.

### Adding Real Data

Replace the `create_sample_hyperspectral_data()` function with your own data loading logic.

## 📊 Performance

- **Sample Data**: 100×100×50 hyperspectral cube
- **Processing Time**: < 2 seconds for most analyses
- **Memory Usage**: Optimized for web deployment
- **Scalability**: Ready for production deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Spectral Python Team**: For the excellent SPy library
- **Flask Community**: For the web framework
- **Matplotlib Team**: For the plotting capabilities

## 📞 Support

If you encounter any issues:

1. Check the [deployment guide](DEPLOYMENT.md)
2. Review the logs in your hosting platform
3. Create an issue in the repository

## 🔗 Links

- [Spectral Python Documentation](http://spectralpython.net/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Deployment Guide](DEPLOYMENT.md)

---

**Made with ❤️ for the hyperspectral community** 