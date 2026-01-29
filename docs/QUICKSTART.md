# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```
**Time**: 2-3 minutes

### Step 2: Train the Model
```bash
cd ml_model
python train_model.py
```
**Time**: 1-2 minutes

### Step 3: Start the Web App
```bash
cd ../web_app
python app.py
```
**Time**: <1 minute

### Step 4: Open in Browser
Visit: `http://localhost:5000`

---

## 📊 Try Your First Prediction

1. Select student attributes:
   - Gender: Female
   - Race/Ethnicity: Group B
   - Parental Education: Bachelor's degree
   - Lunch: Standard
   - Test Prep: Completed

2. Click "🔮 Predict Score"

3. See the prediction result!

---

## 🔄 Stop the Application

Press `Ctrl + C` in the terminal running the Flask app.

---

## 🆘 Common Issues

### Can't find module errors?
```bash
pip install -r requirements.txt
```

### Port 5000 in use?
Edit `web_app/app.py` line: `port=5000` to `port=5001`

### Model not loading?
Make sure you ran: `python train_model.py` in the ml_model folder

---

## 📖 Next Steps

- Read [README.md](../README.md) for detailed documentation
- Explore batch predictions in the web app
- Check the API endpoints for integration
- Modify model parameters in [train_model.py](../ml_model/train_model.py)

Enjoy! 🎉
