from flask import Flask, request, jsonify
from flask_cors import CORS # أضفنا هذه المكتبة

app = Flask(__name__)
CORS(app) # هذا السطر مهم جداً لربط PHP بالـ AI

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    symptoms = data.get('symptoms', '')

    # هنا سيتم استدعاء موديل الـ AI الخاص بك مستقبلاً
    diagnosis = "تحليل أولي: الأعراض تشير إلى احتمالية التهاب فيروسي أو بكتيري. يُفضل استشارة الطبيب لتأكيد التشخيص."
    confidence = 70
    recommendations = "- الراحة التامة وشرب السوائل الدافئة\n- استشارة الطبيب إذا استمرت الأعراض لأكثر من 3 أيام\n- قياس درجة الحرارة بانتظام"

    return jsonify({
        "diagnosis": diagnosis,
        "confidence": confidence,
        "recommendations": recommendations
    })

if __name__ == '__main__':
    # المنصة ستحدد البورت تلقائياً، لذا نتركه 7860 عادة في Hugging Face
    app.run(host='0.0.0.0', port=7860)