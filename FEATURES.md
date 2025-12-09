# AI Image Generator - Features

## 🎨 Core Features

### 1. **Text-to-Image Generation**
- Generate images from text descriptions using Stability AI (Stable Diffusion XL)
- High-quality image output

### 2. **Image Size Options**
- **512x512** - Fast generation
- **1024x1024** - Standard quality (default)

### 3. **Prompt Examples**
Pre-made example prompts to help users get started:
- 🦁 Lion at Sunset
- 🌃 Futuristic City
- 🏔️ Snowy Cabin
- 🚀 Space Astronaut

Click any example to auto-fill the prompt field.

### 4. **Image History**
- Automatically saves last 6 generated images
- Stored in browser's localStorage
- Click any history item to view and reuse the prompt
- Hover to see prompt preview

### 5. **Fullscreen View**
- Click "View Full" button to see image in fullscreen
- Click outside or press X to close
- Better viewing experience for detailed images

### 6. **Download Images**
- Download generated images as PNG files
- Automatic filename with timestamp

### 7. **User Experience**
- Clean, modern UI with gradient background
- Smooth animations and transitions
- Loading spinner during generation
- Error handling with clear messages
- Keyboard shortcut: Press Enter to generate (Shift+Enter for new line)
- Mobile responsive design

## 🚀 How to Use

1. **Enter a prompt** or click an example
2. **Select image size** (optional)
3. **Click "Generate Image"**
4. **Wait** for the AI to create your image
5. **Download** or **View Full** screen
6. **Check history** to revisit previous generations

## 🔧 Technical Stack

- **Backend**: Flask (Python)
- **AI API**: Stability AI (Stable Diffusion XL)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Storage**: Browser localStorage for history

## 📝 Setup Instructions

1. Get your Stability AI API key from https://platform.stability.ai/account/keys
2. Add to `.env` file:
   ```
   STABILITY_API_KEY=your-key-here
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the app:
   ```
   python app.py
   ```
5. Open http://localhost:5000

## 🎯 Future Enhancement Ideas

- Negative prompts (specify what NOT to include)
- Style presets (Realistic, Artistic, Cartoon, etc.)
- Batch generation (multiple variations)
- Image-to-Image editing
- Share to social media
- Dark mode toggle
- Export history as gallery
