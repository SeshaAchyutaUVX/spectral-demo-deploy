# Spectral Python Web Demo - Deployment Guide

This guide will help you deploy the Spectral Python Web Demo to your domain.

## 🚀 Quick Deployment Options

### Option 1: Deploy to Heroku (Recommended for beginners)

1. **Install Heroku CLI** (if not already installed):
   ```bash
   # macOS
   brew install heroku/brew/heroku
   
   # Or download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login to Heroku**:
   ```bash
   heroku login
   ```

3. **Create a new Heroku app**:
   ```bash
   heroku create your-spectral-demo
   ```

4. **Deploy the app**:
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push heroku main
   ```

5. **Open your app**:
   ```bash
   heroku open
   ```

### Option 2: Deploy to Railway

1. **Go to [Railway.app](https://railway.app)**
2. **Connect your GitHub repository**
3. **Select this project**
4. **Railway will automatically detect it's a Python app and deploy**

### Option 3: Deploy to Render

1. **Go to [Render.com](https://render.com)**
2. **Create a new Web Service**
3. **Connect your GitHub repository**
4. **Set build command**: `pip install -r requirements.txt`
5. **Set start command**: `gunicorn wsgi:app`
6. **Deploy**

### Option 4: Deploy to DigitalOcean App Platform

1. **Go to [DigitalOcean App Platform](https://cloud.digitalocean.com/apps)**
2. **Create a new app**
3. **Connect your GitHub repository**
4. **Select Python as the environment**
5. **Deploy**

### Option 5: Deploy to AWS Elastic Beanstalk

1. **Install AWS CLI and EB CLI**
2. **Initialize EB project**:
   ```bash
   eb init
   ```
3. **Create environment**:
   ```bash
   eb create spectral-demo
   ```
4. **Deploy**:
   ```bash
   eb deploy
   ```

## 🌐 Custom Domain Setup

### For Heroku:
```bash
heroku domains:add yourdomain.com
```

### For Railway:
- Go to your app settings
- Add custom domain
- Update DNS records as instructed

### For Render:
- Go to your app settings
- Add custom domain
- Update DNS records

## 🔧 Environment Variables

Set these environment variables in your deployment platform:

```bash
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
```

## 📁 Project Structure

```
spectral-web-demo/
├── app.py              # Main Flask application
├── wsgi.py             # WSGI entry point
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku/Railway configuration
├── templates/         # HTML templates
│   └── index.html
└── DEPLOYMENT.md     # This file
```

## 🛠️ Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run locally**:
   ```bash
   python app.py
   ```

3. **Access at**: http://localhost:8080

## 🔍 Testing Your Deployment

After deployment, test these endpoints:

- **Main page**: `https://yourdomain.com/`
- **Health check**: `https://yourdomain.com/health`
- **API endpoints**: 
  - `https://yourdomain.com/api/sample_data`
  - `https://yourdomain.com/api/spectral_analysis`
  - `https://yourdomain.com/api/classification`
  - `https://yourdomain.com/api/feature_extraction`

## 🚨 Troubleshooting

### Common Issues:

1. **Port issues**: Make sure your app uses `PORT` environment variable
2. **Dependencies**: Ensure all packages in `requirements.txt` are compatible
3. **Memory limits**: Some platforms have memory limits for free tiers
4. **Build timeouts**: Large packages like numpy may need more build time

### Debug Commands:

```bash
# Check logs (Heroku)
heroku logs --tail

# Check logs (Railway)
railway logs

# Check logs (Render)
# Available in dashboard
```

## 📊 Performance Optimization

For production deployments:

1. **Enable caching** for static assets
2. **Use CDN** for better global performance
3. **Monitor memory usage** - spectral processing can be memory-intensive
4. **Consider upgrading** to paid tiers for better performance

## 🔐 Security Considerations

1. **Change the SECRET_KEY** in production
2. **Enable HTTPS** (automatic on most platforms)
3. **Set up proper CORS** if needed
4. **Monitor for abuse** - computational resources are limited

## 📈 Scaling Considerations

- **Free tiers** have limitations on compute time
- **Upgrade plans** for more resources
- **Consider serverless** for cost optimization
- **Monitor usage** to avoid overages

## 🎯 Next Steps

After successful deployment:

1. **Customize the UI** for your brand
2. **Add more spectral analysis features**
3. **Integrate with real hyperspectral data**
4. **Add user authentication** if needed
5. **Set up monitoring and analytics**

---

**Need help?** Check the platform-specific documentation or create an issue in the repository. 