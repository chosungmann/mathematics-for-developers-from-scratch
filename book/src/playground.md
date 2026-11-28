# 실험실

이 페이지는 책의 부품이 제대로 동작하는지 확인하는 곳이에요. 수식, 실행
칸, 움직이는 그림을 하나씩 모아 뒀어요. 책을 쓰는 사람에게는 사용법
안내이기도 해요.

## 수식

문장 안에 들어가는 수식은 이렇게 보여요. 직선의 식은 $y = wx + b$예요.

따로 떼어 놓는 수식은 이렇게 보여요. 예측이 얼마나 틀렸는지를 재는 평균
제곱 오차예요.

$$
L = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

첨자가 여러 개 들어간 수식도 깨지지 않아야 해요. 신경망의 한 층에서 $i$번째
출력은 $z_i = \sum_{j} w_{ij} x_j + b_i$이고, 여기에 활성화 함수를 씌우면
$a_i = \sigma(z_i)$가 돼요.

## 실행 칸

실행 칸은 이 페이지 안에서 파이썬을 돌려요. 코드를 고치고 **실행**을
누르면 아래 결과가 바뀌어요. 누르기 전에 보이는 결과는 미리 계산해 둔
거예요. 파이썬은 처음 실행할 때 한 번 내려받아요.

<div class="run-cell">

```python
{{#include ../../examples/playground/hello_numpy.py}}
```

```text
{{#include output/playground/hello_numpy.txt}}
```

</div>

한 페이지의 실행 칸은 변수를 함께 써요. 아래 칸은 위 칸이 만든 `x`와 `y`를
그대로 써서 그래프를 그려요. 아래 칸부터 실행해도 위 칸이 먼저 실행돼요.

<div class="run-cell">

```python
{{#include ../../examples/playground/plot_line.py}}
```

```text
{{#include output/playground/plot_line.txt}}
```

![점 일곱 개를 이은 직선 그래프](output/playground/plot_line.svg)

</div>

### 이 페이지에서 해 볼 것

- `slope`를 다른 숫자로 고치고 아래 칸을 실행해요. 그래프의 기울기가
  바뀌어야 해요.
- `print(1 / 0)`을 넣고 실행해요. 파이썬의 오류 메시지가 나오고, 고쳐서 다시
  실행할 수 있어야 해요.
- `while True: pass`를 넣고 실행해요. 페이지는 계속 움직여야 하고, **중지**를
  누르면 멈춰야 해요.
- **처음으로**를 누르면 코드와 결과가 페이지를 열었을 때로 돌아가요.
- 글자를 입력하는 중에 Shift+Enter를 누르면 실행돼요.
