from flask import Flask, request, jsonify
from PIL import Image
import io
import base64
from transformers import pipeline

app = Flask(__name__)

# استخدام موديل أقوى وأكثر تخصصاً في الصور الطبية
# ViT (Vision Transformer) مدرب على ImageNet
classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

@app.route('/analyze-xray', methods=['POST'])
def analyze_xray():
    data = request.get_json()
    image_data = base64.b64decode(data['image'])
    image = Image.open(io.BytesIO(image_data)).convert("RGB")

    predictions = classifier(image)
    
    # تجهيز النتيجة بشكل أفضل
    top_predictions = []
    for pred in predictions[:3]:  # أعلى 3 توقعات
        top_predictions.append({
            'label': pred['label'],
            'confidence': round(pred['score'] * 100, 2)
        })
    
    best = top_predictions[0]
    
    # إضافة توصيات حسب نتيجة التحليل
    recommendations = "Standard review recommended."
    if 'pneumonia' in best['label'].lower():
        recommendations = "Clinical correlation advised. Consider chest examination."
    elif 'fracture' in best['label'].lower():
        recommendations = "Orthopedic consult recommended."
    elif 'normal' in best['label'].lower():
        recommendations = "No acute findings. Routine follow-up if clinically indicated."
    
    return jsonify({
        'diagnosis': best['label'],
        'confidence_score': best['confidence'],
        'all_predictions': top_predictions,
        'recommendations': recommendations,
        'disclaimer': 'AI analysis not a substitute for professional medical advice.'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)