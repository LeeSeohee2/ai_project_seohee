// 화면에서 사용할 요소를 가져옵니다.
const nameInput   = document.getElementById("nameInput");   // 이름 입력창
const startButton = document.getElementById("startButton"); // 실습 시작 버튼
const messageArea = document.getElementById("messageArea"); // 메시지 표시 영역

// DOM 요소를 정상적으로 찾았는지 확인합니다.
// 요소를 못 찾으면 null이 되어 이후 코드에서 에러가 납니다.
if (!nameInput || !startButton || !messageArea) {
  console.error("필요한 HTML 요소를 찾지 못했습니다. id 이름을 확인해주세요.");
}

// 메시지를 화면에 보여주는 함수입니다.
// text: 보여줄 문장, type: "success"(성공) 또는 "warning"(경고)
function showMessage(text, type) {
  // 이전 메시지를 지워서 한 번에 하나만 보이게 합니다.
  messageArea.innerHTML = "";

  // 메시지를 담을 div 박스를 새로 만듭니다.
  const messageBox = document.createElement("div");

  // "message success" 또는 "message warning" 클래스를 설정합니다.
  // "message"는 기본 스타일, "success"/"warning"은 색상 스타일입니다.
  messageBox.className = `message ${type}`;

  // 메시지 텍스트를 안전하게 넣습니다.
  messageBox.textContent = text;

  // 완성된 메시지 박스를 화면에 추가합니다.
  messageArea.appendChild(messageBox);
}

// 버튼을 눌렀을 때 실행할 함수입니다.
function handleStartClick() {
  // 입력창의 값을 가져오고, 앞뒤 공백을 제거합니다.
  // 예: "  홍길동  " → "홍길동"
  const name = nameInput.value.trim();

  // 이름이 있으면 성공 메시지, 없으면 경고 메시지를 보여줍니다.
  if (name) {
    showMessage(`${name}님, 환영합니다! AI 협업 개발 실습을 시작합니다.`, "success");
  } else {
    showMessage("이름을 입력한 뒤 다시 시도해주세요", "warning");
  }
}

// 버튼 클릭 이벤트를 연결합니다.
startButton.addEventListener("click", handleStartClick);

// Enter 키를 눌러도 버튼을 누른 것과 같이 동작하게 합니다.
nameInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    handleStartClick();
  }
});
