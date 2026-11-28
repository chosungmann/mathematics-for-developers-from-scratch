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

  function start() {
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
