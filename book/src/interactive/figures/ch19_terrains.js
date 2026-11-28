// 19장과 20장의 그림이 함께 쓰는 지형들. 그래디언트의 식은
// examples/ch19/test_ch19.py가 수치 미분과 대조한다.

export const TERRAINS = [
  {
    name: "길쭉한 골짜기",
    f: (x, y) => 0.5 * x * x + 4 * y * y,
    gradient: (x, y) => [x, 8 * y],
    levels: [0.3, 1, 2, 4, 7, 11, 16, 24],
    start: [-2.5, 1.5],
  },
  {
    name: "둥근 그릇",
    f: (x, y) => x * x + y * y,
    gradient: (x, y) => [2 * x, 2 * y],
    levels: [0.5, 1, 2, 3, 4.5, 6, 8, 11],
    start: [-2.5, 1.5],
  },
  {
    name: "골짜기 둘",
    f: (x, y) => (x * x - 1) ** 2 + y * y + 0.3 * x,
    gradient: (x, y) => [4 * x * (x * x - 1) + 0.3, 2 * y],
    levels: [-0.2, 0, 0.3, 0.7, 1.2, 2, 4, 8, 16],
    start: [0.2, 1.5],
  },
  {
    name: "안장",
    f: (x, y) => x * x - y * y,
    gradient: (x, y) => [2 * x, -2 * y],
    levels: [-6, -4, -2, -1, -0.2, 0.2, 1, 2, 4, 6],
    start: [-2.5, 0],
  },
  {
    name: "언덕과 골짜기",
    f: (x, y) => Math.sin(x) * Math.cos(y) + 0.1 * (x * x + y * y),
    gradient: (x, y) => [Math.cos(x) * Math.cos(y) + 0.2 * x, -Math.sin(x) * Math.sin(y) + 0.2 * y],
    levels: [-0.6, -0.3, 0, 0.3, 0.6, 1, 1.5, 2],
    start: [2, 1.5],
  },
];
