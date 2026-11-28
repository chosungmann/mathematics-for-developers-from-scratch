// 18장의 두 그림이 함께 쓰는 곡면들. 그래디언트의 식은
// examples/ch18/test_ch18.py가 수치 미분과 대조한다.

export const SURFACES = [
  {
    name: "둥근 그릇: x² + y²",
    f: (x, y) => x * x + y * y,
    gradient: (x, y) => [2 * x, 2 * y],
    levels: [0.5, 1, 2, 3, 4, 6, 8, 10],
  },
  {
    name: "길쭉한 그릇: x² + 2y²",
    f: (x, y) => x * x + 2 * y * y,
    gradient: (x, y) => [2 * x, 4 * y],
    levels: [0.5, 1, 2, 4, 6, 8, 12, 16],
  },
  {
    name: "안장: x² − y²",
    f: (x, y) => x * x - y * y,
    gradient: (x, y) => [2 * x, -2 * y],
    levels: [-6, -4, -2, -1, -0.2, 0.2, 1, 2, 4, 6],
  },
  {
    name: "기운 평면: x + 2y",
    f: (x, y) => x + 2 * y,
    gradient: () => [1, 2],
    levels: [-6, -4, -2, 0, 2, 4, 6],
  },
  {
    name: "언덕과 골짜기: sin x · cos y",
    f: (x, y) => Math.sin(x) * Math.cos(y),
    gradient: (x, y) => [Math.cos(x) * Math.cos(y), -Math.sin(x) * Math.sin(y)],
    levels: [-0.8, -0.5, -0.2, 0, 0.2, 0.5, 0.8],
  },
];
