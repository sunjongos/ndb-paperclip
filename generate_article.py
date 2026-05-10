import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# 1. Define content
title = "[단독] 남양주백병원-파이헬스케어, 지역사회 실명·치매 예방장벽 허물다...'4대 안질환 및 뇌건강 지킴이 캠페인'"
subtitle = "서울대병원 공동 개발 AI '닥터아이' 도입... 단 1회 안저촬영으로 눈·뇌 융합 정밀 검사 제공해 시민들 '탄성'"

content_blocks = [
    '(남양주=본지) "사진 한 번 찍었는데 내 눈 건강부터 뇌 질환 위험까지 단번에 분석된다니 믿기지 않네요."',
    "남양주백병원(병원장 최선종) 내 특별 부스. 진료 대기 중이던 한 시민이 첨단 안저 카메라 장비 '크리스탈뷰(Crystalvue)' 앞에 앉자, 정장 차림의 직원이 능숙하게 기기를 조작했다. 찰칵 소리와 함께 촬영된 환자의 망막 이미지는 즉시 듀얼 모니터로 전송되었고, 인공지능(AI) 솔루션은 불과 몇 초 만에 안질환 및 뇌·혈관 질환의 이상 유무를 세밀하게 분석해 냈다. 옆에서 검사 과정을 지켜보던 시민들의 입에서는 연신 놀라움의 탄성이 터져 나왔다.",
    "남양주백병원과 의료 AI 선도기업 파이헬스케어(Piehealthcare)가 지난 3월 31일부터 4월 1일까지 이틀간 공동으로 주관한 '남양주 시민을 위한 4대 실명질환 및 뇌 건강 지킴이 캠페인'의 생생한 현장 모습이다.",
    {"type": "image", "src": r"C:\Users\USER\Downloads\KakaoTalk_20260403_105122005.jpg", "caption": "남양주백병원 3층에 마련된 '닥터아이' 눈·뇌 건강 지킴이 캠페인 특별 부스 전경"},
    "이번 캠페인은 대학병원급 첨단 의료 AI 기술의 문턱을 획기적으로 낮춰 시민들의 주도적인 건강 관리를 돕기 위해 야심 차게 마련됐다. 행사 기간 동안 병원 3층에 특별 조성된 전용 부스에는 최신 안저 카메라와 AI 분석 소프트웨어가 설치되어 지역 주민 누구나 비용 부담 없이 초정밀 검진을 직접 체험할 수 있었다.",
    "■ 서울대병원 빅데이터와 트랜스포머 기술이 빚어낸 혁신 AI '닥터아이'",
    "이번 캠페인을 성공으로 이끈 일등 공신은 파이헬스케어와 남양주백병원 산하 LCK lab과 서울대학교병원이 공동 개발한 최첨단 AI 컴퓨터조력진단기기(CAD), '닥터아이(Dr. Eye)'다.",
    "실제 현장에 설치된 안내 부스 백월에는 'AI 안저 이미지를 통한 모든 질환의 발견(Discovering All Diseases Through AI-Powered Fundus Images)'이라는 파이헬스케어의 원대한 비전이 선명하게 적혀 있었다. 기존의 안저 검사가 시력 저하와 직결되는 4대 주요 안질환 스크리닝에 국한되었다면, 닥터아이는 이를 훌쩍 뛰어넘어 X-EYE(눈), X-BRAIN(뇌), X-CARDIO(심혈관) 등의 통합 AI 솔루션을 통해 치매와 뇌혈관협착 등 중증 질환 징후까지 단층 촬영으로 포착해낸다.",
    "닥터아이의 탁월한 우수성에 대해 본 솔루션의 전체 연구 개발을 직접 총괄한 서울대병원 신경과 이순태 교수(최고자문위원, CAO)는 \"닥터아이는 기존 안저 CAD AI 검사 중 가장 방대하고 질이 좋은 서울대학교병원의 자체 의료 빅데이터를 이용하여 철저하게 학습되었다\"라고 설명하며, \"특히 AI 모델 설계에 있어서도 진일보한 트랜스포머(Transformer) 방식을 채택하여 세계에서 가장 우수하고 정교한 진단 성능을 자랑하는 획기적인 프로그램\"이라고 강조했다. 더불어 실제 임상 현장의 도입 및 제품 경험(CPX) 최적화에는 남양주백병원 최선종 병원장(CPXO)이 참여해 시너지 효과를 극대화했다.",
    {"type": "image", "src": r"C:\Users\USER\Downloads\KakaoTalk_20260403_105122005_01.jpg", "caption": "의료진의 도움으로 닥터아이 안저 검사를 진행 중인 지역 주민의 모습"},
    "■ 당뇨합병증 철벽 방어... 지역 사회 선도 거점병원으로 도약",
    "더불어 이번 AI 솔루션 최적화에 기여한 남양주백병원 뇌신경센터 강진호 병원장(연구위원)은 실질적인 임상 활용 가치에 주목했다. 강진호 병원장은 \"당뇨병은 전 단계나 초기 상태에서도 당뇨병성 신경병증과 당뇨성 망막병증이 조기에 나타날 수 있으며, 자칫 실명 등 매우 심각한 합병증으로 이어질 우려가 크다\"라고 심각성을 바탕으로 설명하며, \"이번 혁신적인 닥터아이 안저 카메라를 전격 도입함으로써 이러한 치명적인 당뇨 합병증을 조기에 발견하고 적기에 치료할 수 있는 새로운 전담 진료 프로토콜을 원내에 확립할 예정\"이라고 강한 의지를 밝혔다.",
    "이처럼 캠페인 현장은 단순한 무료 검진 혜택을 넘어 미래 첨단 의료가 구체적인 현실이 되는 체험의 장이었다. 검사를 마친 한 시민은 '첨단 최신 의료기기라고 해서 막연히 겁을 먹었는데 과정이 상상 이상으로 간편했다. 진단 결과를 직관적으로 이해할 수 있어 몹시 든든했다'며 만족감을 표했다.",
    "최첨단 AI 의료 기술이 대학병원의 울타리를 넘어 남양주백병원을 통해 일상 속 지역 주민들의 곁으로 한 걸음 더 따뜻하게 다가온 지금, 파이헬스케어와의 전략적 시너지가 새롭게 그려나갈 지역사회의 스마트 건강 지도가 자못 기대된다."
]

target_dir = r"C:\Users\USER\OneDrive\바탕 화면\언론기사\2026년 4월 언론기사"
file_name = "남양주백병원_닥터아이_캠페인_보도자료"

# Create HTML
html_path = os.path.join(target_dir, f"{file_name}.html")
html_content = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: 'Noto Sans KR', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
            line-height: 1.8;
            color: #2d3748;
            max-width: 800px;
            margin: 0 auto;
            padding: 40px 20px;
            background-color: #f7fafc;
        }}
        .article-container {{
            background-color: #ffffff;
            padding: 50px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.05);
        }}
        h1.title {{
            font-size: 28px;
            color: #1a202c;
            margin-bottom: 15px;
            letter-spacing: -0.5px;
            line-height: 1.4;
            font-weight: 800;
        }}
        h2.subtitle {{
            font-size: 18px;
            color: #4a5568;
            font-weight: 600;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 2px solid #edf2f7;
            line-height: 1.6;
        }}
        p {{
            margin-bottom: 22px;
            font-size: 16.5px;
            text-align: justify;
            word-break: keep-all;
        }}
        p:first-of-type {{
            font-weight: 700;
            color: #2b6cb0;
            font-size: 17px;
        }}
        .subheading {{
            font-size: 21px;
            font-weight: 800;
            color: #2c5282;
            margin-top: 45px;
            margin-bottom: 20px;
            letter-spacing: -0.3px;
        }}
        .img-container {{
            text-align: center;
            margin: 35px 0;
        }}
        .img-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}
        .img-caption {{
            font-size: 14px;
            color: #718096;
            margin-top: 10px;
            text-align: center;
        }}
        .quote {{
            position: relative;
            background-color: #ebf8ff;
            border-left: 5px solid #3182ce;
            padding: 18px 25px;
            margin: 25px 0;
            font-size: 17.5px;
            color: #2a4365;
            font-weight: 600;
            line-height: 1.7;
            border-radius: 4px;
        }}
        .footer {{
            margin-top: 60px;
            text-align: right;
            font-size: 14px;
            color: #a0aec0;
            border-top: 1px solid #edf2f7;
            padding-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="article-container">
        <h1 class="title">{title}</h1>
        <h2 class="subtitle">{subtitle}</h2>
"""

for p in content_blocks:
    if isinstance(p, dict):
        # Image rendering safely for browser
        file_uri = "file:///" + p['src'].replace("\\", "/")
        html_content += f"""        <div class="img-container">
            <img src="{file_uri}" alt="{p['caption']}" />
            <div class="img-caption">▲ {p['caption']}</div>
        </div>\n"""
    elif p.startswith('■'):
        html_content += f'        <div class="subheading">{p}</div>\n'
    elif '이순태 교수' in p and '"' in p:
        html_content += f'        <p>{p}</p>\n' 
    elif '강진호 병원장' in p and '"' in p:
        html_content += f'        <p>{p}</p>\n' 
    else:
        html_content += f'        <p>{p}</p>\n'

html_content += """
        <div class="footer">
            배포 일자: 2026. 04. 03 | 남양주백병원 홍보실
        </div>
    </div>
</body>
</html>
"""

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

# Create DOCX
docx_path = os.path.join(target_dir, f"{file_name}.docx")
doc = Document()

# Title
title_paragraph = doc.add_paragraph()
title_run = title_paragraph.add_run(title)
title_run.font.size = Pt(22)
title_run.font.bold = True
title_run.font.color.rgb = RGBColor(0, 0, 0)
title_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Subtitle
sub_paragraph = doc.add_paragraph()
sub_run = sub_paragraph.add_run(subtitle)
sub_run.font.size = Pt(14)
sub_run.font.bold = True
sub_run.font.color.rgb = RGBColor(80, 80, 80)
sub_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph() # Spacer

# Content
for p in content_blocks:
    if isinstance(p, dict):
        try:
            # Add Image
            img_para = doc.add_paragraph()
            img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = img_para.add_run()
            run.add_picture(p['src'], width=Inches(6.0))
            
            # Add Caption
            caption_para = doc.add_paragraph()
            caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption_run = caption_para.add_run(f"▲ {p['caption']}")
            caption_run.font.size = Pt(9)
            caption_run.font.color.rgb = RGBColor(120, 120, 120)
        except Exception as e:
            print(f"Error adding image {p['src']}: {e}")
    else:
        paragraph = doc.add_paragraph()
        run = paragraph.add_run(p)
        if p.startswith('■'):
            run.font.bold = True
            run.font.size = Pt(14)
            paragraph.paragraph_format.space_before = Pt(18)
            paragraph.paragraph_format.space_after = Pt(8)
        else:
            run.font.size = Pt(11)
            paragraph.paragraph_format.line_spacing = 1.6
            if p == content_blocks[0]: # first phrase highlighted
                run.font.bold = True
                run.font.color.rgb = RGBColor(43, 108, 176)

# Save DOCX
doc.save(docx_path)

print(f"Successfully updated files with modified quotes at {target_dir}")
