# 🎨 AI Image Generator

A beautiful, feature-rich web application for generating images from text descriptions using AI.

## ✨ Features

### Core Functionality
- 🎨 **Text-to-Image Generation** - Create stunning images from text prompts
- 📏 **Multiple Size Options** - Square, Landscape, Portrait, Wide, and Tall formats
- 💡 **Prompt Examples** - Quick-start templates to inspire creativity
- 🔍 **Fullscreen View** - View images in full resolution
- 💾 **Download Images** - Save generated images to your device

### Sharing Options
- 📱 **Native Device Share** - Share via Nearby Share, Bluetooth, Email, etc.
- 💬 **WhatsApp** - Direct share to WhatsApp
- 📘 **Facebook** - Share to Facebook
- 🐦 **Twitter** - Share to Twitter
- 📋 **Copy to Clipboard** - Copy image for pasting anywhere

### User Experience
- 📚 **Image History** - Automatically saves your last 3 generations
- 🗑️ **Clear History** - Manage your saved images
- ⌨️ **Keyboard Shortcuts** - Press Enter to generate (Shift+Enter for new line)
- 📱 **Mobile Responsive** - Works perfectly on all devices
- 🎭 **Smooth Animations** - Beautiful transitions and effects

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## 🎯 How to Use

1. **Enter a prompt** - Describe the image you want to create
2. **Select size** (optional) - Choose from available dimensions
3. **Click "Generate Image"** - Wait for AI to create your image
4. **Download or Share** - Save or share your creation
5. **View History** - Access your recent generations

## 🖼️ Supported Image Sizes

- **1024x1024** - Square (default)
- **1152x896** - Landscape
- **896x1152** - Portrait
- **1216x832** - Wide
- **832x1216** - Tall

## 🔧 Technology Stack

- **Backend**: Flask (Python)
- **AI API**: Pollinations.ai (Free, no API key required)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Storage**: Browser localStorage for history

## 💡 Why Pollinations.ai?

- ✅ **Completely Free** - No costs or limits
- ✅ **No API Key Required** - Works out of the box
- ✅ **No Sign-up Needed** - Start generating immediately
- ✅ **Good Quality** - Produces high-quality images
- ✅ **Fast** - Quick generation times

## 📝 Tips for Better Results

1. **Be Specific** - Include details about style, lighting, colors, etc.
2. **Use Descriptive Language** - "A majestic lion at sunset" vs "lion"
3. **Mention Art Style** - "photorealistic", "oil painting", "digital art"
4. **Include Composition** - "close-up", "wide angle", "aerial view"

## 🎨 Example Prompts

- "A serene mountain landscape at sunset with a lake reflection"
- "A futuristic city with flying cars and neon lights at night"
- "A cozy cabin in a snowy forest with smoke from the chimney"
- "An astronaut floating in space with Earth in the background"
- "A magical forest with glowing mushrooms and fireflies"

## 🛠️ Project Structure

```
text-to-image/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   └── style.css         # CSS styles
├── .gitignore            # Git ignore file
├── .env                  # Environment variables (not needed for Pollinations.ai)
├── README.md             # This file
└── FEATURES.md           # Detailed features documentation
```

## 🔒 Privacy & Security

- Images are generated via Pollinations.ai API
- No data is stored on our servers
- History is saved locally in your browser
- You can clear history anytime

## 🐛 Troubleshooting

### Image generation is slow
- This is normal - AI image generation takes time
- Larger sizes take longer to generate
- Be patient, it's worth the wait!

### Share to WhatsApp not working
- Image will auto-download first
- Then WhatsApp opens with your message
- Manually attach the downloaded image

### History not saving
- Check if browser localStorage is enabled
- Try clearing old history if storage is full
- History is limited to last 3 images

## 📄 License

This project is open source and available for personal and educational use.

## 🙏 Credits

- **AI Generation**: [Pollinations.ai](https://pollinations.ai/)
- **Icons**: Emoji
- **Framework**: Flask

## 🚀 Future Enhancements

- [ ] Negative prompts
- [ ] Style presets
- [ ] Batch generation
- [ ] Image-to-Image editing
- [ ] Dark mode
- [ ] More AI models

---

**Made with ❤️ using AI**
