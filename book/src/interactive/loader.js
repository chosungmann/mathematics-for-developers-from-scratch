// 페이지에 실행 칸이나 움직이는 그림이 있을 때만 그 부품을 불러온다.
// 아무것도 없는 페이지에서는 이 파일 말고는 내려받지 않는다.
(function () {
  "use strict";

  // mdBook이 페이지마다 넣어 주는 값. 책의 맨 위 디렉터리로 가는 상대 경로다.
  const root = typeof path_to_root === "string" ? path_to_root : "";
  const base = new URL(root + "interactive/", document.baseURI);

  function load(name) {
    return import(new URL(name, base).href);
  }

  // mdBook은 화살표 키로 앞뒤 장을 넘기고 s 키로 검색을 연다. 실행 칸에서 코드를
  // 고치거나 그림의 점과 슬라이더를 키보드로 움직일 때는 그 단축키가 끼어들지
  // 않게, 키 입력이 문서까지 올라가지 않도록 막는다.
  function keepKeysInside(container) {
    container.addEventListener("keydown", (event) => {
      event.stopPropagation();
    });
  }

  function start() {
    for (const container of document.querySelectorAll(".run-cell, .interactive-figure")) {
      keepKeysInside(container);
    }

    if (document.querySelector(".run-cell")) {
      load("run_cell.js")
        .then((module) => module.mountAll(document))
        .catch((error) => console.error("실행 칸을 불러오지 못했어요.", error));
    }

    for (const container of document.querySelectorAll(".interactive-figure")) {
      const name = container.dataset.figure;
      load("figures/" + name + ".js")
        .then((module) => module.mount(container))
        .catch((error) => {
          console.error("그림 " + name + "을(를) 불러오지 못했어요.", error);
          container.textContent = "그림을 불러오지 못했어요.";
        });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
