// 실행 칸과 움직이는 그림이 쓰는 데이터 파일을 내려받는다.
//
// 데이터는 저장소에도 책 사이트에도 두지 않는다. 브라우저가 공개된 위치에서 직접 받는다.
// 원래 위치(UCI)는 다른 사이트의 페이지가 읽는 것을 허락하지 않아서(CORS), 같은 파일을
// 싣고 있는 scikit-learn 저장소의 것을 jsDelivr로 받는다. 받은 뒤에는 SHA-256으로
// scripts/download_data.py가 받는 원본과 같은 파일인지 확인한다.

export const DATA_FILES = {
  // Alpaydin, E. & Kaynak, C. (1998). Optical Recognition of Handwritten Digits.
  // UCI Machine Learning Repository. https://doi.org/10.24432/C50P49. CC BY 4.0.
  "data/optdigits.tes": {
    url: "https://cdn.jsdelivr.net/gh/scikit-learn/scikit-learn@1.7.2/sklearn/datasets/data/digits.csv.gz",
    compressed: true,
    sha256: "6ebb3d2fee246a4e99363262ddf8a00a3c41bee6014c373ed9d9216ba7f651b8",
  },
};

const downloads = new Map();

async function download(path) {
  const { url, compressed, sha256 } = DATA_FILES[path];
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`${path}을(를) 내려받지 못했어요 (${response.status}).`);
  }
  // 서버나 브라우저가 이미 풀어서 줬을 수도 있으므로, gzip의 머리 두 바이트를 보고 정한다.
  let bytes = new Uint8Array(await response.arrayBuffer());
  if (compressed && bytes[0] === 0x1f && bytes[1] === 0x8b) {
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
    bytes = new Uint8Array(await new Response(stream).arrayBuffer());
  }
  const digest = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  const hex = Array.from(digest, (byte) => byte.toString(16).padStart(2, "0")).join("");
  if (hex !== sha256) {
    throw new Error(`${path}의 내용이 기대한 것과 달라요.`);
  }
  return bytes;
}

// 파일의 바이트를 돌려준다. 한 페이지에서 같은 파일은 한 번만 받는다.
export function loadDataFile(path) {
  if (!downloads.has(path)) {
    const promise = download(path);
    promise.catch(() => downloads.delete(path));
    downloads.set(path, promise);
  }
  return downloads.get(path);
}

// 코드가 언급하는 데이터 파일의 경로를 찾는다.
export function dataFilesIn(code) {
  return Object.keys(DATA_FILES).filter((path) => code.includes(path));
}
