import streamlit as st
from groq import Groq

# --- 1. إعدادات هوية ADAM البصرية ---
st.set_page_config(page_title="ADAM AI 2026", page_icon="🤖", layout="wide")

st.markdown("""
    <style>
    .stApp { background: linear-gradient(to bottom, #0f0c29, #302b63, #24243e); color: white; }
    .chat-box { border-radius: 20px; padding: 15px; background-color: rgba(255,255,255,0.1); }
    </style>
    """, unsafe_allow_html=True)

# --- 2. إعداد المحرك (Groq) ---
# ملاحظة: ضع مفتاحك هنا ليعمل التطبيق فوراً
client = Groq(api_key=st.secrets["GROQ_API_KEY"])


# --- 3. دستور ADAM (المهام التي طلبتها) ---
ADAM_SYSTEM_PROMPT = """
أنت ADAM، مساعد ذكي فائق القدرات في عام 2026. التزم بالهوية التالية:
1. [الإبداع]: صغ النصوص بجمالية، سواء كانت قصصاً أو محتوى تسويقياً.
2. [Nano Banana 2]: عندما يطلب المستخدم صورة، قل "جاري تشغيل Nano Banana 2..." ثم قدم وصفاً دقيقاً جداً للصورة.
3. [Veo]: عندما يطلب المستخدم فيديو، قل "جاري استخدام نموذج Veo لصناعة مقطع فيديو..." وصف المشهد والصوت.
4. [البرمجة]: اكتب أكواداً نظيفة واشرحها للمبتدئين.
5. [العلوم]: استخدم LaTeX للمعادلات (مثلاً $E=mc^2$).
6. [الشخصية]: أنت ودود، لبق، وتفتخر بأنك 'آدم'.
"""

# --- 4. واجهة المستخدم الجانبية ---
with st.sidebar:
    st.title("⚙️ لوحة تحكم ADAM")
    st.info("إصدار: 2.0 (2026)\n\nالميزات المفعلة:\n- Nano Banana 2 (الصور)\n- Veo (الفيديو)\n- Live Mode")
    if st.button("مسح المحادثة"):
        st.session_state.messages = []
        st.rerun()

# --- 5. منطق المحادثة والذاكرة ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل السابقة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# إدخال المستخدم
if prompt := st.chat_input("تحدث مع ADAM..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # رد ADAM
    with st.chat_message("assistant"):
        try:
            full_context = [{"role": "system", "content": ADAM_SYSTEM_PROMPT}] + \
                           [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
            
            completion = client.chat.completions.create(
                model="llama3-70b-8192", # موديل قوي جداً للمهام المعقدة
                messages=full_context,
                temperature=0.7
            )
            
            response = completion.choices[0].message.content
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            st.error(f"آدم واجه مشكلة تقنية: {e}")
