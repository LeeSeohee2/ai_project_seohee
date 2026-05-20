import streamlit as st

# 브라우저 탭에 표시될 기본 정보를 설정합니다.
st.set_page_config(page_title="First Streamlit App")

# 앱의 제목과 기본 설명입니다.
st.title("AI 협업 개발 실습")
st.write("첫 번째 Streamlit 앱입니다.")

# 화면을 구분해 주는 선입니다.
st.divider()

# 사용자 안내 문구입니다.
st.write("아래에 이름을 입력하고 버튼을 눌러 실습을 시작해보세요.")

# 이름을 입력받는 창입니다.
name = st.text_input("이름을 입력하세요")

# 버튼을 누르면 이름에 따라 메시지를 보여줍니다.
if st.button("실습 시작"):
    if name.strip():
        st.success(f"{name}님, 환영합니다! AI 협업 개발 실습을 시작합니다.")
    else:
        st.warning("이름을 먼저 입력해주세요.")


# 워크플로우
# step1 - 요구사항 작성 - AI전달 
# step2 - codex가 생성 - AI가 초안 코드 생성 
# step3 - 사람 검토 - 개발자님 확인 
        #   실행 되는가?
        #   버튼 눌리는가?
        #   이름 입력이 정상인가?
# step4 - 클로드 코드 분석 
# step5 - 리팩토링 
#       # 함수 분리 가능
#        입력 검증 개선 가능
#        UI 코드 정리 가능

# step6 - 테스트 및 검증
#      실행 후 정상 동작 확인
# step7 - Git 저장

# 협업 구조
# codex - 개발자 - 클로드코드 - 개발자
# 데이터 결측치
# 데이터가 비어 있거나
# 한글 깨짐 공백, 특수문자
