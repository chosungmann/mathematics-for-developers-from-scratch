// 5장: 원 위의 점을 돌리면 그 세로 위치(사인)와 가로 위치(코사인)가 물결을 그린다.
// 왼쪽이 반지름 1인 원, 오른쪽이 각도를 가로축에 펼친 그래프다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const CENTER = -1.5; // 원의 중심의 가로 위치
const RED = "#dc2626";

export function mount(container) {
  let degrees = 60;
  let showing = "sin";

  const plane = createPlane(container, { xRange: [-2.8, 6.8], yRange: [-1.6, 1.6], equalScale: true });
  plane.addCircle({ x: CENTER, y: 0, radius: 1 });
  const wave = plane.addCurve((x) => (x < 0 || x > 2 * Math.PI ? NaN : showing === "sin" ? Math.sin(x) : Math.cos(x)), {
    color: RED,
  });
  const radius = plane.addSegment({ color: COLORS.ink });
  const horizontal = plane.addSegment({ color: COLORS.blue, width: 4 });
  const vertical = plane.addSegment({ color: RED, width: 4 });
  const link = plane.addSegment({ color: COLORS.muted, dashed: true, width: 1 });
  const onWave = plane.addPoint({ x: 0, y: 0, color: RED });
  const readout = createReadout(container);
  const valueReadout = createReadout(container);

  const onCircle = plane.addPoint({
    x: CENTER,
    y: 0,
    color: COLORS.orange,
    draggable: true,
    label: "원 위의 점",
    // 끄는 방향의 각도만 쓰고, 점은 원 위에 붙여 둔다.
    onMove(x, y) {
      let angle = Math.atan2(y, x - CENTER);
      if (angle < 0) {
        angle += 2 * Math.PI;
      }
      degrees = Math.round((angle * 180) / Math.PI / 5) * 5;
      slider.set(degrees);
      return draw();
    },
  });

  function draw() {
    const angle = (degrees * Math.PI) / 180;
    const cosine = Math.cos(angle);
    const sine = Math.sin(angle);
    const x = CENTER + cosine;
    radius.set(CENTER, 0, x, sine);
    horizontal.set(CENTER, 0, x, 0);
    vertical.set(x, 0, x, sine);
    const value = showing === "sin" ? sine : cosine;
    onWave.set(angle, value);
    if (showing === "sin") {
      link.set(x, sine, angle, sine);
    } else {
      link.set(angle, 0, angle, value);
    }
    readout.set(`θ = ${degrees}도 = ${formatNumber(angle, 2)} 라디안`);
    valueReadout.set(`가로 cos θ = ${formatNumber(cosine, 3)}    세로 sin θ = ${formatNumber(sine, 3)}`);
    return [x, sine];
  }

  function refresh() {
    wave.update();
    const [x, y] = draw();
    onCircle.set(x, y);
  }

  const slider = createSlider(container, {
    label: "각도 θ (도)",
    minimum: 0,
    maximum: 360,
    step: 5,
    value: degrees,
    onInput(value) {
      degrees = value;
      refresh();
    },
  });
  const toggle = createButton(container, {
    label: "코사인 물결 보기",
    onClick() {
      showing = showing === "sin" ? "cos" : "sin";
      toggle.textContent = showing === "sin" ? "코사인 물결 보기" : "사인 물결 보기";
      refresh();
    },
  });
  refresh();
}
