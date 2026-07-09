import streamlit as st
import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Công ty TNHH Kiểm toán U&I - Văn phòng TP.HCM",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR PREMIUM DESIGN ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap');

/* Overall body text and background */
.stApp {
    background-color: #f8f9fa;
    font-family: 'Inter', sans-serif;
    color: #2d3748;
}

/* Hide default streamlit decoration */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Custom Headers */
h1, h2, h3 {
    font-family: 'Montserrat', sans-serif !important;
    color: #0c2340 !important;
}

/* Hero Banner */
.hero-section {
    background: linear-gradient(135deg, #0c2340 0%, #1d3557 100%);
    color: white;
    padding: 50px 40px;
    border-radius: 16px;
    box-shadow: 0 10px 30px rgba(12, 35, 64, 0.15);
    margin-bottom: 35px;
    position: relative;
}
.hero-section::after {
    content: '';
    position: absolute;
    top: 0;
    right: 0;
    width: 300px;
    height: 100%;
    background: radial-gradient(circle, rgba(197, 160, 89, 0.15) 0%, rgba(0,0,0,0) 70%);
    pointer-events: none;
}
.hero-title {
    font-size: 2.5rem;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 8px;
    font-family: 'Montserrat', sans-serif;
}
.hero-subtitle {
    font-size: 1.15rem;
    color: #c5a059 !important;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 25px;
    font-family: 'Montserrat', sans-serif;
}
.hero-description {
    font-size: 1.05rem;
    color: #e2e8f0;
    line-height: 1.6;
    max-width: 850px;
}

/* Custom CSS Cards */
.service-card {
    background-color: white;
    border-radius: 12px;
    padding: 30px 25px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03);
    border: 1px solid rgba(226, 232, 240, 0.8);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    height: 100%;
    margin-bottom: 20px;
}
.service-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 15px 30px rgba(12, 35, 64, 0.08);
    border-color: #c5a059;
}
.service-icon {
    font-size: 2.2rem;
    color: #c5a059;
    margin-bottom: 15px;
}
.service-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: #0c2340;
    margin-bottom: 12px;
    font-family: 'Montserrat', sans-serif;
}
.service-body {
    font-size: 0.95rem;
    color: #4a5568;
    line-height: 1.6;
}

/* Glassmorphism Card for sidebars or alerts */
.info-glass-card {
    background: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(10px);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(197, 160, 89, 0.25);
    margin-bottom: 20px;
}

/* Highlight badge */
.badge-highlight {
    background-color: #f7ebd3;
    color: #8c6d31;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 700;
    display: inline-block;
    margin-bottom: 15px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Stats box */
.stat-box {
    text-align: center;
    padding: 20px 10px;
    background-color: white;
    border-radius: 10px;
    border: 1px solid #edf2f7;
    box-shadow: 0 2px 10px rgba(0,0,0,0.02);
}
.stat-number {
    font-size: 2rem;
    font-weight: 800;
    color: #0c2340;
    margin-bottom: 5px;
    font-family: 'Montserrat', sans-serif;
}
.stat-number-gold {
    font-size: 2rem;
    font-weight: 800;
    color: #c5a059;
    margin-bottom: 5px;
    font-family: 'Montserrat', sans-serif;
}
.stat-label {
    font-size: 0.9rem;
    color: #718096;
    font-weight: 500;
}

/* Sidebar styling overrides */
[data-testid="stSidebar"] {
    background-color: #071527 !important;
}
[data-testid="stSidebar"] hr {
    border-color: #1a365d !important;
}
[data-testid="stSidebar"] label {
    color: #cbd5e0 !important;
    font-weight: 600;
}

/* Custom buttons */
.stButton>button {
    background: linear-gradient(135deg, #0c2340 0%, #173b64 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 24px !important;
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 10px rgba(12, 35, 64, 0.15) !important;
}
.stButton>button:hover {
    background: linear-gradient(135deg, #c5a059 0%, #d8b773 100%) !important;
    color: #0c2340 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 15px rgba(197, 160, 89, 0.3) !important;
}

/* List with Gold bullet points */
.custom-list {
    list-style-type: none;
    padding-left: 0;
}
.custom-list li {
    position: relative;
    padding-left: 25px;
    margin-bottom: 12px;
    font-size: 0.95rem;
    line-height: 1.5;
}
.custom-list li::before {
    content: "✦";
    position: absolute;
    left: 0;
    color: #c5a059;
    font-size: 1.1rem;
    top: -2px;
}

/* Footer Section */
.footer-wrap {
    background-color: #0c2340;
    color: #cbd5e0;
    padding: 40px 30px;
    border-radius: 12px 12px 0 0;
    margin-top: 50px;
}
.footer-title {
    color: #ffffff;
    font-family: 'Montserrat', sans-serif;
    font-weight: 700;
    font-size: 1.2rem;
    border-bottom: 2px solid #c5a059;
    padding-bottom: 8px;
    margin-bottom: 15px;
}
.footer-link {
    color: #c5a059;
    text-decoration: none;
}
.footer-link:hover {
    color: #ffffff;
    text-decoration: underline;
}

/* Interactive card backgrounds for Quiz */
.quiz-card {
    background-color: #f7fafc;
    border-left: 5px solid #0c2340;
    padding: 15px 20px;
    border-radius: 4px 8px 8px 4px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)


# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 25px; padding-top: 15px;">
        <h1 style="color: #ffffff; font-family: 'Montserrat', sans-serif; font-weight: 800; font-size: 1.8rem; margin: 0; letter-spacing: 1px;">U&I AUDIT</h1>
        <div style="color: #c5a059; font-size: 0.8rem; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; margin-top: 5px;">Unique & Indispensable</div>
        <hr style="border: 0; border-top: 1px solid #1a365d; margin: 20px 0 10px 0;">
    </div>
    """, unsafe_allow_html=True)
    
    # Custom Radio styling for navigation
    menu = st.radio(
        "DANH MỤC TRUY CẬP",
        [
            "🏠 Trang chủ", 
            "🏢 Văn phòng TP.HCM", 
            "💼 Dịch vụ chuyên nghiệp", 
            "📊 Tiện ích Doanh nghiệp", 
            "📞 Đăng ký & Liên hệ"
        ],
        index=0
    )
    
    st.markdown("""
    <div style="margin-top: 40px; padding: 15px; background: rgba(255, 255, 255, 0.03); border-radius: 8px; border: 1px solid rgba(255,255,255,0.05);">
        <p style="color: #c5a059; font-size: 0.85rem; font-weight: 700; font-family: 'Montserrat', sans-serif; margin-bottom: 5px;">HOTLINE TƯ VẤN</p>
        <p style="color: #ffffff; font-size: 1rem; font-weight: 600; margin: 0;">📞 (028) 3526 0103</p>
        <p style="color: #a0aec0; font-size: 0.75rem; margin-top: 5px;">Văn phòng TP.HCM</p>
    </div>
    """, unsafe_allow_html=True)


# --- PAGE 1: TRANG CHỦ ---
if menu == "🏠 Trang chủ":
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">CÔNG TY TNHH KIỂM TOÁN U&I</h1>
        <div class="hero-subtitle">Thành viên mạng lưới tư vấn toàn cầu JPA International</div>
        <p class="hero-description">
            Được thành lập từ tháng 10/2001, Công ty Kiểm toán U&I (Uniaudit) tự hào là một trong những công ty kiểm toán nội địa hàng đầu tại Việt Nam. Chúng tôi đồng hành cùng sự thành công của hàng nghìn doanh nghiệp thuộc mọi thành phần kinh tế bằng các giải pháp tài chính, kế toán và thuế chuẩn mực, tối ưu.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Overview Columns
    col1, col2 = st.columns([7, 5])
    
    with col1:
        st.markdown("### Về Chúng Tôi")
        st.write("""
        Công ty TNHH Kiểm toán U&I được hình thành bởi đội ngũ chuyên gia, kiểm toán viên dày dạn kinh nghiệm thực tiễn từ các tập đoàn và viện nghiên cứu tài chính uy tín. 
        Với hơn **20 năm phát triển**, chúng tôi tự hào sở hữu đội ngũ chuyên nghiệp có năng lực chuyên môn vượt trội, được đào tạo bài bản và có chứng chỉ hành nghề do Bộ Tài chính Việt Nam cấp.
        """)
        
        # Triết lý You & I
        st.markdown("""
        <div class="info-glass-card">
            <h4 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0;">💡 Ý nghĩa thương hiệu: U & I (You and I)</h4>
            <p style="font-size:0.95rem; line-height:1.5; color:#4a5568; margin-bottom:0;">
                Tên gọi <b>U&I (You and I - Bạn và Tôi)</b> thể hiện triết lý cốt lõi của công ty: mối quan hệ đồng hành, hợp tác chặt chẽ giữa Kiểm toán U&I và Khách hàng. Chúng tôi không chỉ là đơn vị cung cấp dịch vụ độc lập, mà là người bạn đồng hành tin cậy, thấu hiểu khó khăn và cùng doanh nghiệp kiến tạo những giá trị bền vững.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Tiêu chí hoạt động
        st.markdown("### Tiêu Chí Hoạt Động Cốt Lõi")
        
        col_t1, col_t2, col_t3 = st.columns(3)
        with col_t1:
            st.markdown("""
            <div style="border-top: 3px solid #c5a059; padding-top: 15px;">
                <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-bottom:5px;">⚖️ Độc Lập</h5>
                <p style="font-size:0.85rem; color:#718096; line-height:1.4;">Đảm bảo tính khách quan và pháp lý tối cao trong từng báo cáo kiểm toán.</p>
            </div>
            """, unsafe_allow_html=True)
        with col_t2:
            st.markdown("""
            <div style="border-top: 3px solid #c5a059; padding-top: 15px;">
                <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-bottom:5px;">🎯 Khách Quan</h5>
                <p style="font-size:0.85rem; color:#718096; line-height:1.4;">Đánh giá dựa trên bằng chứng xác thực và tuân thủ các chuẩn mực chuẩn xác.</p>
            </div>
            """, unsafe_allow_html=True)
        with col_t3:
            st.markdown("""
            <div style="border-top: 3px solid #c5a059; padding-top: 15px;">
                <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-bottom:5px;">🤝 Trung Thực</h5>
                <p style="font-size:0.85rem; color:#718096; line-height:1.4;">Cung cấp số liệu chân thực, phản ánh đúng tình trạng sức khỏe tài chính doanh nghiệp.</p>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### U&I Qua Những Con Số")
        
        # Impressive stats grid
        s_col1, s_col2 = st.columns(2)
        with s_col1:
            st.markdown("""
            <div class="stat-box">
                <div class="stat-number-gold">20+</div>
                <div class="stat-label">Năm Kinh Nghiệm</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
            st.markdown("""
            <div class="stat-box">
                <div class="stat-number">1,000+</div>
                <div class="stat-label">Khách Hàng Đã Phục Vụ</div>
            </div>
            """, unsafe_allow_html=True)
        with s_col2:
            st.markdown("""
            <div class="stat-box">
                <div class="stat-number">50+</div>
                <div class="stat-label">Chuyên Gia Cấp Cao</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
            st.markdown("""
            <div class="stat-box">
                <div class="stat-number-gold">3+</div>
                <div class="stat-label">Văn Phòng Toàn Quốc</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)
        st.markdown("### Mạng Lưới Quốc Tế")
        st.write("""
        U&I Audit là thành viên chính thức của **JPA International** - mạng lưới các hãng kế toán, kiểm toán và tư vấn kinh doanh độc lập chuyên nghiệp trải khắp hơn **80 quốc gia**. 
        Nhờ đó, chúng tôi có đủ năng lực cung cấp các dịch vụ chất lượng chuẩn quốc tế, hỗ trợ các doanh nghiệp đa quốc gia và tập đoàn FDI đầu tư vào Việt Nam.
        """)


# --- PAGE 2: VĂN PHÒNG TP.HCM ---
elif menu == "🏢 Văn phòng TP.HCM":
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <span class="badge-highlight">TIÊU ĐIỂM CHI NHÁNH</span>
        <h2 style="margin-top:0;">Văn Phòng Đại Diện TP. Hồ Chí Minh</h2>
        <p style="font-size:1.05rem; color:#718096;">Đồng hành cùng cộng đồng doanh nghiệp năng động tại trung tâm kinh tế lớn nhất Việt Nam.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 7])
    
    with col1:
        st.markdown("""
        <div style="background-color: white; padding: 25px; border-radius: 12px; border: 1px solid #edf2f7; box-shadow: 0 4px 15px rgba(0,0,0,0.02);">
            <h4 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0; border-bottom:2px solid #c5a059; padding-bottom:8px;">📍 Địa Chỉ Văn Phòng</h4>
            <p style="font-size:1.1rem; font-weight:600; color:#0c2340; margin-bottom:15px;">
                Tòa nhà FOSCO, Số 40 Bà Huyện Thanh Quan, Phường Võ Thị Sáu, Quận 3, TP. Hồ Chí Minh
            </p>
            <table style="width: 100%; border-collapse: collapse; margin-top: 15px;">
                <tr style="border-bottom: 1px solid #edf2f7;">
                    <td style="padding: 10px 0; font-weight: 600; color: #718096; width: 35%;">📞 Điện thoại:</td>
                    <td style="padding: 10px 0; color: #0c2340; font-weight: 500;">(028) 3526 0103</td>
                </tr>
                <tr style="border-bottom: 1px solid #edf2f7;">
                    <td style="padding: 10px 0; font-weight: 600; color: #718096;">📠 Số Fax:</td>
                    <td style="padding: 10px 0; color: #0c2340;">(028) 3526 0104</td>
                </tr>
                <tr style="border-bottom: 1px solid #edf2f7;">
                    <td style="padding: 10px 0; font-weight: 600; color: #718096;">✉️ Email:</td>
                    <td style="padding: 10px 0; color: #c5a059; font-weight: 500;">info@uniaudit.vn</td>
                </tr>
                <tr>
                    <td style="padding: 10px 0; font-weight: 600; color: #718096;">🌐 Website:</td>
                    <td style="padding: 10px 0;"><a href="https://uniaudit.vn" target="_blank" style="color: #0c2340; text-decoration: underline; font-weight:500;">uniaudit.vn</a></td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
        
        st.markdown("##### 📞 Đường dây nóng dịch vụ chuyên biệt:")
        st.markdown("""
        <ul class="custom-list">
            <li><b>Dịch vụ Kiểm toán:</b> 0902 588 358</li>
            <li><b>Dịch vụ Kế toán - Thuế:</b> 0838 113 113</li>
            <li><b>Hỗ trợ Phần mềm Kế toán:</b> 0949 804 515</li>
        </ul>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("#### 🗺️ Bản đồ Chỉ đường")
        # Embed real Google Maps iframe
        st.markdown("""
        <div style="border-radius: 12px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.05); border: 1px solid #edf2f7;">
            <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3919.467366367375!2d106.6872583!3d10.7754687!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x31752f3af5e6c71b%3A0xc48de27cb7040409!2s40%20B%C3%A0%20Huy%E1%BB%87n%20Thanh%20Quan%2C%20Ph%C6%B0%E1%BB%9Dng%20V%C3%B5%20Th%E1%BB%8B%20S%C3%A1u%2C%20Qu%E1%BA%ADn%203%2C%20Th%C3%A0nh%20ph%E1%BB%91%20H%E1%BB%93%20Ch%C3%AD%20Minh!5e0!3m2!1svi!2s!4v1700000000000!5m2!1svi!2s" width="100%" height="340" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<hr style='border: 0; border-top: 1px solid #edf2f7; margin: 40px 0;'>", unsafe_allow_html=True)
    
    st.markdown("### Hệ thống mạng lưới văn phòng U&I Audit")
    col_v1, col_v2, col_v3 = st.columns(3)
    
    with col_v1:
        st.markdown("""
        <div style="background-color: white; padding: 20px; border-radius: 8px; border: 1px solid #edf2f7; height: 100%;">
            <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0;">🏢 Trụ sở chính (Bình Dương)</h5>
            <p style="font-size:0.9rem; color:#4a5568; line-height:1.5; margin-bottom:5px;">Tòa nhà U&I, số 9 đường Ngô Gia Tự, Phường Chánh Nghĩa, TP. Thủ Dầu Một, Tỉnh Bình Dương.</p>
            <p style="font-size:0.85rem; color:#718096; margin:0;">📞 (0274) 381 6289</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col_v2:
        st.markdown("""
        <div style="background-color: white; padding: 20px; border-radius: 8px; border: 1px solid #edf2f7; height: 100%;">
            <h5 style="color:#c5a059; font-family:'Montserrat'; font-weight:700; margin-top:0;">🏢 Chi nhánh TP.HCM</h5>
            <p style="font-size:0.9rem; color:#4a5568; line-height:1.5; margin-bottom:5px;">Tòa nhà FOSCO, Số 40 Bà Huyện Thanh Quan, Phường Võ Thị Sáu, Quận 3, TP. Hồ Chí Minh.</p>
            <p style="font-size:0.85rem; color:#718096; margin:0;">📞 (028) 3526 0103</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col_v3:
        st.markdown("""
        <div style="background-color: white; padding: 20px; border-radius: 8px; border: 1px solid #edf2f7; height: 100%;">
            <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0;">🏢 Chi nhánh Hà Nội</h5>
            <p style="font-size:0.9rem; color:#4a5568; line-height:1.5; margin-bottom:5px;">Tầng 5, Tòa nhà HL, số 82 ngõ 82 phố Duy Tân, Phường Dịch Vọng Hậu, Quận Cầu Giấy, Hà Nội.</p>
            <p style="font-size:0.85rem; color:#718096; margin:0;">📞 (024) 3795 6289</p>
        </div>
        """, unsafe_allow_html=True)


# --- PAGE 3: DỊCH VỤ CHUYÊN NGHIỆP ---
elif menu == "💼 Dịch vụ chuyên nghiệp":
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <span class="badge-highlight">GIẢI PHÁP TOÀN DIỆN</span>
        <h2 style="margin-top:0;">Dịch Vụ Chuyên Nghiệp Chất Lượng Cao</h2>
        <p style="font-size:1.05rem; color:#718096;">Chúng tôi cung cấp giải pháp tối ưu được may đo riêng theo nhu cầu đặc thù của doanh nghiệp.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 4 Service Cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="service-card">
            <div class="service-icon">🔍</div>
            <div class="service-title">Kiểm Toán & Đảm Bảo</div>
            <div class="service-body">
                Cung cấp báo cáo khách quan, chính xác về tình trạng tài chính của doanh nghiệp, giúp tăng uy tín với cơ quan quản lý nhà nước, ngân hàng và nhà đầu tư.
                <ul style="margin-top: 10px; padding-left: 20px;">
                    <li>Kiểm toán Báo cáo Tài chính định kỳ</li>
                    <li>Kiểm toán Quyết toán vốn đầu tư dự án hoàn thành</li>
                    <li>Soát xét thông tin tài chính định kỳ</li>
                    <li>Kiểm toán vì mục đích đặc biệt (M&A, tái cơ cấu, vay vốn)</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <div class="service-icon">🧾</div>
            <div class="service-title">Tư Vấn Thuế & Pháp Lý</div>
            <div class="service-body">
                Hỗ trợ doanh nghiệp tối ưu hóa chi phí thuế một cách hợp pháp, đảm bảo tuân thủ đầy đủ các quy định pháp luật thuế phức tạp tại Việt Nam.
                <ul style="margin-top: 10px; padding-left: 20px;">
                    <li>Tư vấn và lập tờ khai thuế (GTGT, TNDN, TNCN)</li>
                    <li>Soát xét rủi ro Thuế trước khi cơ quan Thuế thanh tra</li>
                    <li>Tư vấn giao dịch liên kết & lập Hồ sơ xác định giá thị trường</li>
                    <li>Đại diện hỗ trợ làm việc trực tiếp với cơ quan Thuế</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="service-card">
            <div class="service-icon">📊</div>
            <div class="service-title">Dịch Vụ Kế Toán Doanh Nghiệp</div>
            <div class="service-body">
                Đảm bảo ghi nhận giao dịch tài chính chuẩn xác, chuẩn mực kế toán Việt Nam (VAS) và quốc tế (IFRS), giúp ban điều hành đưa ra các quyết định chiến lược.
                <ul style="margin-top: 10px; padding-left: 20px;">
                    <li>Ghi chép sổ sách và lập báo cáo tài chính trọn gói</li>
                    <li>Thiết lập và tư vấn tối ưu hệ thống kế toán nội bộ</li>
                    <li>Cung cấp và triển khai giải pháp phần mềm kế toán chuyên sâu</li>
                    <li>Đào tạo, nâng cao nghiệp vụ bộ máy kế toán doanh nghiệp</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <div class="service-icon">💡</div>
            <div class="service-title">Tư Vấn Quản Trị & Kinh Doanh</div>
            <div class="service-body">
                Đồng hành tư vấn các chiến lược tài chính, cấu trúc doanh nghiệp và quản trị rủi ro để vận hành hệ thống hiệu quả, phát triển bền vững.
                <ul style="margin-top: 10px; padding-left: 20px;">
                    <li>Tư vấn quản trị rủi ro tài chính doanh nghiệp</li>
                    <li>Thiết kế hệ thống kiểm soát nội bộ (Internal Control)</li>
                    <li>Thẩm định tài chính chuyên sâu (Due Diligence) trong M&A</li>
                    <li>Tư vấn lập dự án đầu tư và kế hoạch tài chính dài hạn</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)


# --- PAGE 4: TIỆN ÍCH DOANH NGHIỆP ---
elif menu == "📊 Tiện ích Doanh nghiệp":
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <span class="badge-highlight">CÔNG CỤ TƯƠNG TÁC</span>
        <h2 style="margin-top:0;">Tiện Ích Doanh Nghiệp & Tự Đánh Giá</h2>
        <p style="font-size:1.05rem; color:#718096;">Nhận ngay phân tích sơ bộ về rủi ro và ước tính ngân sách dịch vụ kiểm toán cho doanh nghiệp.</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 Ước tính phí kiểm toán", "🛡️ Tự đánh giá rủi ro tuân thủ"])
    
    with tab1:
        st.markdown("### 📊 Công cụ Ước tính phí kiểm toán sơ bộ (Tham khảo)")
        st.write("""
        Công cụ này tính toán phí dịch vụ kiểm toán dựa trên các tham số cơ bản như loại hình doanh nghiệp, tổng doanh thu và lĩnh vực hoạt động. 
        *Lưu ý: Phí thực tế có thể thay đổi tùy thuộc vào trạng thái sổ sách, số lượng tài khoản ngân hàng, kho bãi và địa điểm thực tế.*
        """)
        
        col_inp, col_out = st.columns([5, 5])
        
        with col_inp:
            st.markdown("##### ⚙️ Thông số doanh nghiệp:")
            firm_type = st.selectbox(
                "1. Loại hình doanh nghiệp:",
                [
                    "Doanh nghiệp có vốn đầu tư nước ngoài (FDI)",
                    "Doanh nghiệp tư nhân / SME Việt Nam",
                    "Tập đoàn lớn / Công ty Đại chúng, Niêm yết"
                ]
            )
            
            revenue = st.slider(
                "2. Tổng doanh thu năm (tỷ VNĐ):",
                min_value=5,
                max_value=1000,
                value=50,
                step=5
            )
            
            assets = st.slider(
                "3. Tổng giá trị tài sản (tỷ VNĐ):",
                min_value=5,
                max_value=1000,
                value=40,
                step=5
            )
            
            industry = st.selectbox(
                "4. Lĩnh vực hoạt động chính:",
                [
                    "Sản xuất / Xây dựng (Nhiều hàng tồn kho, công nợ dài hạn)",
                    "Thương mại / Bán lẻ / Xuất nhập khẩu (Hàng hóa, phân phối)",
                    "Dịch vụ / Công nghệ / Tài chính (Ít hàng tồn kho vật lý)"
                ]
            )
            
        with col_out:
            st.markdown("##### 💰 Kết quả tính toán sơ bộ:")
            
            # Fee logic calculation
            base_fee = 22000000.0 # 22 million VND base fee
            
            # Firm type multiplier
            if "FDI" in firm_type:
                mult_type = 1.3
            elif "Đại chúng" in firm_type:
                mult_type = 1.7
            else:
                mult_type = 1.0
                
            # Scale cost (based on revenue and assets size)
            size_cost = (revenue * 180000) + (assets * 180000)
            
            # Industry multiplier
            if "Sản xuất" in industry:
                mult_ind = 1.25
            elif "Thương mại" in industry:
                mult_ind = 1.05
            else:
                mult_ind = 0.90
                
            calculated_fee = (base_fee + size_cost) * mult_type * mult_ind
            
            # Convert to millions for nice display
            fee_min = round((calculated_fee * 0.9) / 1000000, 1)
            fee_max = round((calculated_fee * 1.1) / 1000000, 1)
            
            st.markdown(f"""
            <div style="background-color: #0c2340; color: white; padding: 30px; border-radius: 12px; text-align: center; box-shadow: 0 4px 15px rgba(12,35,64,0.15);">
                <p style="color: #c5a059; font-weight: 700; font-size: 0.9rem; text-transform: uppercase; margin-bottom: 5px; letter-spacing:1px;">KHOẢNG PHÍ KIỂM TOÁN ƯỚC TÍNH</p>
                <h2 style="color: #ffffff !important; font-size: 2.2rem; font-weight: 800; margin: 10px 0;">{fee_min} - {fee_max} Triệu VNĐ</h2>
                <p style="font-size: 0.85rem; color: #a0aec0; margin-bottom: 0;">Chưa bao gồm thuế VAT và phí công tác thực tế</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
            
            st.markdown("""
            <div class="info-glass-card" style="margin-bottom:0;">
                <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0;">📋 Các yếu tố tối ưu phí kiểm toán:</h5>
                <ul style="font-size:0.85rem; color:#4a5568; padding-left:15px; margin-bottom:0;">
                    <li>Hệ thống sổ sách rõ ràng, đối chiếu công nợ đầy đủ từ trước.</li>
                    <li>Sử dụng phần mềm kế toán hiện đại, có hệ thống ERP.</li>
                    <li>Cung cấp tài liệu nhanh chóng theo Checklist yêu cầu của kiểm toán viên.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("💡 Bạn cần bảng báo giá chính thức? Hãy chuyển sang trang 'Đăng ký & Liên hệ' để được phòng kinh doanh liên hệ trực tiếp.")

    with tab2:
        st.markdown("### 🛡️ Trắc nghiệm tự đánh giá rủi ro Tuân thủ Kế toán & Thuế")
        st.write("""
        Hãy dành 2 phút trả lời nhanh 5 câu hỏi dưới đây để phát hiện sớm các rủi ro tuân thủ kế toán/thuế mà doanh nghiệp của bạn có thể đối mặt khi có thanh tra thuế.
        """)
        
        # Quiz state management
        if 'quiz_submitted' not in st.session_state:
            st.session_state.quiz_submitted = False
            st.session_state.quiz_score = 0
            
        with st.form("quiz_form"):
            st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
            q1 = st.radio(
                "Q1: Doanh nghiệp của bạn có thực hiện đối chiếu định kỳ giữa sổ chi tiết công nợ (phải thu, phải trả) và sổ cái kế toán kèm theo biên bản ký nhận không?",
                [
                    "A. Có thực hiện đối chiếu đầy đủ hàng tháng hoặc hàng quý (02 điểm)",
                    "B. Có đối chiếu nhưng thực hiện không đều, chỉ làm cuối năm (01 điểm)",
                    "C. Không đối chiếu định kỳ hoặc chỉ làm khi phát sinh tranh chấp công nợ (0 điểm)"
                ]
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
            q2 = st.radio(
                "Q2: Vấn đề giao dịch liên kết (Transfer Pricing) - Công ty có phát sinh giao dịch tài chính/mua bán với công ty mẹ/công ty liên kết và đã lập hồ sơ xác định giá chưa?",
                [
                    "A. Đã lập và cập nhật Hồ sơ Giao dịch liên kết đầy đủ đúng hạn (02 điểm)",
                    "B. Có phát sinh nhưng chưa lập hồ sơ hoặc chỉ kê khai sơ sài các biểu mẫu (0 điểm)",
                    "C. Doanh nghiệp hoàn toàn không có giao dịch với bên liên kết (02 điểm)"
                ]
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
            q3 = st.radio(
                "Q3: Việc lưu trữ chứng từ gốc (hóa đơn, hợp đồng thương mại, biên bản bàn giao, chứng từ thanh toán ngân hàng >20 triệu) được thực hiện ra sao?",
                [
                    "A. Lưu trữ bản cứng đầy đủ khoa học và có file scan lưu trữ đám mây hệ thống (02 điểm)",
                    "B. Có lưu trữ nhưng còn thiếu sót một số hợp đồng mua bán hoặc biên bản bàn giao (01 điểm)",
                    "C. Không lưu trữ có hệ thống, thường xuyên thất lạc hoặc thiếu chứng từ gốc (0 điểm)"
                ]
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
            q4 = st.radio(
                "Q4: Doanh nghiệp kê khai lương làm căn cứ đóng Bảo hiểm xã hội (BHXH) và Thuế Thu nhập cá nhân (TNCN) cho nhân viên như thế nào?",
                [
                    "A. Kê khai đúng, đủ theo thu nhập thực tế của người lao động (02 điểm)",
                    "B. Có cơ cấu lương thành các khoản phụ cấp miễn thuế/BHXH nhưng hồ sơ chứng minh chưa chặt chẽ (01 điểm)",
                    "C. Đóng bảo hiểm xã hội theo mức lương tối thiểu vùng khác xa mức thu nhập thực nhận (0 điểm)"
                ]
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
            q5 = st.radio(
                "Q5: Tần suất rà soát các tài khoản kế toán tạm ứng (TK 141), phải thu khác (TK 138), phải trả khác (TK 338) như thế nào?",
                [
                    "A. Rà soát liên tục hàng tháng và thu hồi dứt điểm trong năm tài chính (02 điểm)",
                    "B. Chỉ rà soát cuối năm, số dư tạm ứng cá nhân tồn đọng qua nhiều năm chưa hoàn ứng (01 điểm)",
                    "C. Không kiểm soát sát sao, số dư tạm ứng rất lớn và không có hồ sơ giải trình chi tiết (0 điểm)"
                ]
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
            submit_quiz = st.form_submit_button("Nộp kết quả tự đánh giá")
            
        if submit_quiz:
            score = 0
            # Q1
            if q1.startswith("A"): score += 2
            elif q1.startswith("B"): score += 1
            # Q2
            if q2.startswith("A") or q2.startswith("C"): score += 2
            # Q3
            if q3.startswith("A"): score += 2
            elif q3.startswith("B"): score += 1
            # Q4
            if q4.startswith("A"): score += 2
            elif q4.startswith("B"): score += 1
            # Q5
            if q5.startswith("A"): score += 2
            elif q5.startswith("B"): score += 1
            
            st.session_state.quiz_score = score
            st.session_state.quiz_submitted = True
            
        if st.session_state.quiz_submitted:
            st.markdown("#### 📊 Kết quả kiểm tra sức khỏe tuân thủ:")
            
            points = st.session_state.quiz_score
            
            if points >= 8:
                st.markdown(f"""
                <div style="background-color: #d4edda; color: #155724; padding: 20px; border-radius: 8px; border-left: 5px solid #28a745;">
                    <h5 style="margin-top:0; font-weight:700;">🟢 ĐIỂM SỐ: {points}/10 - HỆ THỐNG AN TOÀN</h5>
                    <p style="margin-bottom:0; font-size:0.95rem;">
                        Chúc mừng! Doanh nghiệp của bạn đang thực hiện rất tốt việc tuân thủ pháp luật thuế và quy trình kế toán kiểm soát nội bộ. Hệ thống sổ sách rõ ràng sẽ giúp doanh nghiệp vượt qua các kỳ quyết toán thuế dễ dàng và tối ưu hóa tối đa giá trị doanh nghiệp. Hãy tiếp tục duy trì quy trình kiểm soát này.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            elif points >= 5:
                st.markdown(f"""
                <div style="background-color: #fff3cd; color: #856404; padding: 20px; border-radius: 8px; border-left: 5px solid #ffc107;">
                    <h5 style="margin-top:0; font-weight:700;">🟡 ĐIỂM SỐ: {points}/10 - CÓ RỦI RO TRUNG BÌNH</h5>
                    <p style="margin-bottom:0; font-size:0.95rem;">
                        <b>Cảnh báo:</b> Hệ thống kế toán thuế của bạn có một số lỗ hổng. Việc thiếu hồ sơ chứng minh, chậm trễ đối chiếu hoặc lưu trữ chứng từ chưa khoa học có thể dẫn đến việc cơ quan Thuế loại trừ chi phí được trừ khi tính thuế TNDN, gây truy thu thuế đáng tiếc. Bạn nên thực hiện rà soát chuyên sâu hoặc sử dụng dịch vụ <b>Soát xét Thuế độc lập</b> của U&I Audit để khắc phục sớm các điểm yếu này.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background-color: #f8d7da; color: #721c24; padding: 20px; border-radius: 8px; border-left: 5px solid #dc3545;">
                    <h5 style="margin-top:0; font-weight:700;">🔴 ĐIỂM SỐ: {points}/10 - RỦI RO CỰC KỲ CAO!</h5>
                    <p style="margin-bottom:0; font-size:0.95rem;">
                        <b>BÁO ĐỘNG ĐỎ:</b> Doanh nghiệp đang có rủi ro tuân thủ kế toán và thuế cực kỳ nghiêm trọng. Các vấn đề như thiếu hồ sơ giao dịch liên kết, tạm ứng quá hạn không giải trình, chứng từ thanh toán không hợp lệ và hồ sơ nhân sự/BHXH thiếu chặt chẽ là những mục tiêu hàng đầu bị truy thu Thuế và xử phạt vi phạm hành chính nặng nề. Doanh nghiệp cần lập tức chấn chỉnh hệ thống và thực hiện <b>Kiểm toán/Soát xét khẩn cấp</b> để giảm thiểu thiệt hại trước khi nhận quyết định thanh tra.
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
            st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
            if st.button("Làm lại bài kiểm tra"):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_score = 0
                st.rerun()


# --- PAGE 5: ĐĂNG KÝ TƯ VẤN & LIÊN HỆ ---
elif menu == "📞 Đăng ký & Liên hệ":
    st.markdown("""
    <div style="margin-bottom: 30px;">
        <span class="badge-highlight">KẾT NỐI NGAY</span>
        <h2 style="margin-top:0;">Đăng Ký Tư Vấn & Nhận Báo Giá</h2>
        <p style="font-size:1.05rem; color:#718096;">Gửi yêu cầu của bạn, đội ngũ chuyên viên của U&I Audit sẽ liên hệ hỗ trợ trong vòng 2 giờ làm việc.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_form, col_info = st.columns([7, 5])
    
    with col_form:
        st.markdown("#### ✉️ Yêu cầu Tư văn")
        
        # Success state
        if 'form_submitted' not in st.session_state:
            st.session_state.form_submitted = False
            st.session_state.client_name = ""
            
        if not st.session_state.form_submitted:
            with st.form("contact_form"):
                c_name = st.text_input("Họ và tên người liên hệ *", placeholder="Nhập họ và tên...")
                c_comp = st.text_input("Tên công ty / Doanh nghiệp *", placeholder="Nhập tên doanh nghiệp đầy đủ...")
                
                c_phone = st.text_input("Số điện thoại liên hệ *", placeholder="Nhập số điện thoại di động hoặc số bàn...")
                c_email = st.text_input("Địa chỉ Email *", placeholder="Nhập email làm việc...")
                
                c_service = st.selectbox(
                    "Dịch vụ quan tâm *",
                    [
                        "Kiểm toán Báo cáo Tài chính định kỳ",
                        "Kiểm toán Quyết toán công trình / Dự án",
                        "Tư vấn thuế & Soát xét rủi ro Thuế",
                        "Tư vấn Giao dịch liên kết (Chống chuyển giá)",
                        "Dịch vụ Kế toán trọn gói / Soát xét kế toán",
                        "Tư vấn phần mềm kế toán & Đào tạo nhân sự"
                    ]
                )
                
                c_msg = st.text_area("Yêu cầu chi tiết hoặc mô tả hiện trạng doanh nghiệp", placeholder="Ghi chú thêm về quy mô doanh nghiệp, thời điểm cần báo cáo...")
                
                st.markdown("<p style='font-size:0.8rem; color:#e53e3e;'>* Các trường thông tin bắt buộc phải điền</p>", unsafe_allow_html=True)
                
                submit_btn = st.form_submit_button("Gửi thông tin đăng ký")
                
            if submit_btn:
                if not c_name or not c_comp or not c_phone or not c_email:
                    st.error("⚠️ Vui lòng điền đầy đủ các thông tin bắt buộc đánh dấu sao (*).")
                else:
                    st.session_state.form_submitted = True
                    st.session_state.client_name = c_name
                    st.session_state.client_comp = c_comp
                    st.session_state.client_service = c_service
                    st.rerun()
        else:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #e6fffa 0%, #b2f5ea 100%); border: 1px solid #319795; color: #234e52; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.03);">
                <h4 style="color:#234e52; font-family:'Montserrat'; font-weight:700; margin-top:0;">🎉 GỬI YÊU CẦU THÀNH CÔNG!</h4>
                <p style="font-size:1rem; line-height:1.6;">
                    Kính gửi Anh/Chị <b>{st.session_state.client_name}</b> từ <b>{st.session_state.client_comp}</b>,<br>
                    Yêu cầu tư vấn về dịch vụ <b>{st.session_state.client_service}</b> của quý khách đã được hệ thống của U&I Audit chi nhánh TP.HCM tiếp nhận.
                </p>
                <hr style="border: 0; border-top: 1px solid #319795; margin: 15px 0;">
                <p style="font-size:0.9rem; margin-bottom:0;">
                    📍 Bộ phận kinh doanh và Chuyên gia phụ trách chuyên môn sẽ chủ động liên hệ lại với quý khách thông qua số điện thoại hoặc email đã cung cấp trong vòng <b>2 giờ làm việc</b>. Xin chân thành cảm ơn!
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
            if st.button("Gửi yêu cầu mới"):
                st.session_state.form_submitted = False
                st.rerun()

    with col_info:
        st.markdown("#### 🏢 Thông tin Liên hệ Trực tiếp")
        st.markdown("""
        <div style="background-color: white; padding: 25px; border-radius: 12px; border: 1px solid #edf2f7; box-shadow: 0 2px 10px rgba(0,0,0,0.01); margin-bottom: 25px;">
            <h5 style="color:#0c2340; font-family:'Montserrat'; font-weight:700; margin-top:0;">Văn phòng đại diện TP.HCM</h5>
            <p style="font-size:0.9rem; color:#4a5568; line-height:1.5;">
                🏠 Tòa nhà FOSCO, Số 40 Bà Huyện Thanh Quan, Phường Võ Thị Sáu, Quận 3, TP. Hồ Chí Minh.<br>
                📞 Điện thoại: (028) 3526 0103<br>
                📠 Fax: (028) 3526 0104<br>
                ✉️ Email: info@uniaudit.vn
            </p>
        </div>
        
        <div style="background-color: white; padding: 25px; border-radius: 12px; border: 1px solid #edf2f7; box-shadow: 0 2px 10px rgba(0,0,0,0.01);">
            <h5 style="color:#c5a059; font-family:'Montserrat'; font-weight:700; margin-top:0;">Thời gian làm việc</h5>
            <p style="font-size:0.9rem; color:#4a5568; line-height:1.5; margin-bottom:0;">
                📅 Thứ Hai - Thứ Sáu: 08:00 – 17:00<br>
                📅 Thứ Bảy: 08:00 – 12:00<br>
                🛑 Chủ nhật & Ngày Lễ: Nghỉ làm việc
            </p>
        </div>
        """, unsafe_allow_html=True)


# --- FOOTER SECTION ---
st.markdown("""
<div class="footer-wrap">
    <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 30px;">
        <div style="flex: 2; min-width: 280px;">
            <h4 class="footer-title">CÔNG TY TNHH KIỂM TOÁN U&I</h4>
            <p style="font-size: 0.9rem; color: #a0aec0; line-height: 1.6;">
                U&I Audit là công ty dịch vụ chuyên nghiệp hàng đầu trong các lĩnh vực kiểm toán, kế toán, thuế và tư vấn kinh doanh tại Việt Nam. Chúng tôi cam kết chất lượng dịch vụ ở mức cao nhất, đảm bảo tính tuân thủ pháp lý tối đa cho khách hàng.
            </p>
        </div>
        <div style="flex: 1; min-width: 180px;">
            <h4 class="footer-title">LIÊN KẾT NHANH</h4>
            <ul style="list-style-type: none; padding-left: 0; font-size: 0.9rem; line-height: 2;">
                <li><a href="https://uniaudit.vn" target="_blank" class="footer-link">Trang chủ Uniaudit</a></li>
                <li><a href="http://www.jpainternational.com" target="_blank" class="footer-link">Mạng lưới JPA International</a></li>
                <li><a href="https://unigroup.com.vn" target="_blank" class="footer-link">Tập đoàn U&I Group</a></li>
            </ul>
        </div>
        <div style="flex: 2; min-width: 280px;">
            <h4 class="footer-title">VĂN PHÒNG ĐẠI DIỆN TP.HCM</h4>
            <p style="font-size: 0.9rem; color: #a0aec0; line-height: 1.6;">
                📍 Tòa nhà FOSCO, số 40 Bà Huyện Thanh Quan, Phường Võ Thị Sáu, Quận 3, TP. Hồ Chí Minh.<br>
                📞 Điện thoại: (028) 3526 0103 | Fax: (028) 3526 0104<br>
                ✉️ Email: info@uniaudit.vn
            </p>
        </div>
    </div>
    <hr style="border: 0; border-top: 1px solid #1a365d; margin: 30px 0 20px 0;">
    <div style="display: flex; justify-content: space-between; flex-wrap: wrap; font-size: 0.8rem; color: #718096;">
        <p>© 2026 U&I Audit. Tất cả quyền lợi được bảo lưu.</p>
        <p>Phát triển trên nền tảng Python Streamlit bởi Antigravity AI.</p>
    </div>
</div>
""", unsafe_allow_html=True)
