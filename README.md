# 💊 MediPlain
> Understand your medicine in plain, simple language — instantly.

## 🌟 About
MediPlain helps everyday people understand their prescriptions without 
medical jargon. Just snap a photo, speak, or type a medicine name and 
get a clear, simple explanation powered by AI.

## ✨ Features
- 📷 **Camera** — photograph a medicine label and get instant explanation
- 🎤 **Voice** — speak the medicine name out loud
- ⌨️ **Type** — manually enter any medicine name
- 🤖 **AI-Powered** — uses ASI:One to explain medicines in plain language
- 📱 **Mobile-First** — designed for use on your phone

## 🛠️ Tech Stack
| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS, JavaScript |
| OCR | Tesseract.js |
| Speech | Web Speech API |
| Backend | Python, Flask |
| AI | ASI:One API |
| Hosting | Render.com |

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- ASI:One API key from [asi1.ai](https://asi1.ai)

### Installation
1. Clone the repo
   git clone https://github.com/sunandha-xo/mediplain.git

2. Install backend dependencies
   cd backend
   pip install -r requirements.txt

3. Create .env file in backend folder
   ASI_ONE_API_KEY=your-api-key-here

4. Run the server
   python app.py

5. Open frontend/index.html in browser or go to
   http://localhost:5000

## 📱 How to Use
1. Open the app on your phone
2. Tap **Camera** → point at medicine label → photo taken automatically
3. OR tap **Speak** → say the medicine name
4. OR tap **Type** → enter medicine name manually
5. Results appear instantly!

## ⚠️ Disclaimer
MediPlain is for informational purposes only and is not a substitute 
for professional medical advice. Always consult a qualified doctor 
or pharmacist.

## 👨‍💻 Built at CraterHacks 2026
Built in 24 hours at CraterHacks — an open-ended hackathon for 
ambitious builders.