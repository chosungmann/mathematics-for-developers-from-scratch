# 벡터와 행렬의 미분

> **이 장을 읽으려면**
>
> [18장](ch18_partial_derivatives_and_gradients.md)의 그래디언트와
> "길이 여러 갈래면 더한다", [16장](ch16_chain_rule.md)의 연쇄 법칙,
> [12장](../part2/ch12_one_layer.md)의 층 $\mathbf{z} = \mathbf{W}\mathbf{x}
> + \mathbf{b}$, [11장](../part2/ch11_matrix_multiplication.md)의 전치와
> 모양 규칙이 필요해요.

16장에서 칸 하나의 가중치 하나에 대한 기울기를 구했어요. 세 숫자를
곱했죠. 하지만 진짜 층에는 가중치가 수만 개 있고, 그걸 하나씩 따로
계산하지는 않아요. 2부에서 숫자를 벡터와 행렬로 묶어 한꺼번에
계산했듯이, 미분도 묶어서 한꺼번에 해요.

이 장의 목표는 식 세 개예요. 층 $\mathbf{z} = \mathbf{W}\mathbf{x} +
\mathbf{b}$를 거꾸로 지날 때 쓰는 식이에요.

$$
\frac{\partial L}{\partial \mathbf{b}} = \boldsymbol{\delta}, \qquad
\frac{\partial L}{\partial \mathbf{x}} = \mathbf{W}^\top \boldsymbol{\delta}, \qquad
\frac{\partial L}{\partial \mathbf{W}} = \boldsymbol{\delta} \, \mathbf{x}^\top
$$

역전파는 이 세 식을 층마다 되풀이하는 일이에요. 그러니 이 장을 넘기면
[22장](ch22_backpropagation.md)은 조립만 남아요.

행렬의 미분이라고 하면 어렵게 들리는데, 새로운 수학은 없어요. 편미분을
표로 정리하는 법과, **모양을 맞추는 요령** 하나만 배우면 돼요.

## 야코비안: 편미분을 모은 표

18장의 함수는 입력이 여러 개이고 출력이 하나였어요. 그래서 편미분을
한 줄로 모은 그래디언트가 나왔죠.

층은 입력도 여러 개이고 **출력도 여러 개**예요. 그러면 편미분이
"출력의 수 × 입력의 수"만큼 나와요. 출력 하나마다, 입력 하나마다
"이 입력을 조금 건드리면 이 출력이 얼마나 변하는가"가 하나씩 있으니까요.
이걸 표로 정리한 것이 **야코비안**(Jacobian)이에요.

![2행 3열의 표. 행은 출력 y₁, y₂이고 열은 입력 x₁, x₂, x₃이다. 칸마다 그 출력을 그 입력으로 편미분한 것이 들어 있다](../images/ch21/jacobian_table.svg)

- **행 하나가 출력 하나**예요.
- **열 하나가 입력 하나**예요. 열 하나를 세로로 읽으면 "이 입력을 건드렸을
  때 출력들이 각각 얼마나 변하는가"예요.

코드로는 정의 그대로 만들 수 있어요. 입력을 하나씩 건드려 보고 출력이
변한 비율을 열에 채워요. [14장](ch14_rate_of_change.md)의 수치 미분을 입력마다 한 번씩 하는
거예요.

<div class="run-cell">

```python
{{#include ../../../examples/ch21/jacobian_of_linear.py}}
```

```text
{{#include ../output/ch21/jacobian_of_linear.txt}}
```

</div>

$\mathbf{y} = \mathbf{W}\mathbf{x}$의 야코비안을 쟀더니 **$\mathbf{W}$
그 자체**가 나왔어요.

당연한 결과예요. [3장](../part1/ch03_functions.md)에서 직선 $y = ax$의 기울기는 $a$였죠. 곱해진 수가
곧 기울기였어요. 행렬을 곱하는 함수의 "기울기"는 그 행렬이에요. 원소로
봐도 그래요. $y_1 = w_{11} x_1 + w_{12} x_2 + w_{13} x_3$을 $x_2$로
편미분하면 $w_{12}$만 남아요.

### 세 가지 모양

딥러닝에 나오는 함수의 야코비안은 대개 셋 가운데 하나예요.

![선형 층의 표는 W와 같고, 원소별 함수의 표는 대각선에만 값이 있고, 소프트맥스의 표는 모든 칸에 값이 있다](../images/ch21/patterns.svg)

<div class="run-cell">

```python
{{#include ../../../examples/ch21/jacobian_kinds.py}}
```

```text
{{#include ../output/ch21/jacobian_kinds.txt}}
```

</div>

- **원소별 함수.** ReLU나 시그모이드는 원소마다 따로 적용돼요. 입력의
  첫째 칸은 출력의 첫째 칸에만 영향을 줘요. 그래서 표는 대각선에만 값이
  있고, 그 값은 [15장](ch15_differentiation_rules.md)에서 구한 도함수예요. ReLU의 표에서 가운데가 0인 건
  그 입력이 음수(−1)라서 기울기가 0이기 때문이에요.
- **소프트맥스.** 점수 하나를 올리면 그 확률이 오르고, 합이 1이어야 하니
  나머지가 내려가요. 모든 출력이 움직이니 표가 꽉 차요. 대각선은 양수이고
  나머지는 음수예요.

직접 건드려 보세요. 입력 칸을 누르면 그 칸이 0.1만큼 늘어나고, 출력의
어느 칸이 얼마나 변했는지 보여요.

<div class="interactive-figure" data-figure="ch21_jacobian"></div>

강조된 열에 0.1을 곱한 값과 출력이 실제로 변한 양을 견줘 보세요. 선형
층에서는 정확히 같고, 소프트맥스에서는 거의 같아요. 14장의 "조금 옮기면
기울기 곱하기 옮긴 양만큼 변한다"가 여기서도 그대로 통해요.

## 연쇄 법칙은 표를 곱하는 거예요

16장의 연쇄 법칙은 기울기를 곱했어요. 입력과 출력이 여럿이면 기울기
대신 야코비안을 곱해요. 그 곱이 11장의 **행렬곱**이에요. 11장에서
행렬곱은 변형을 차례로 하는 것이라고 했죠. 같은 이야기예요.

그런데 딥러닝은 야코비안을 실제로 만들지 않아요. 너무 크거든요. 입력과
출력이 4,096개씩인 층 하나의 야코비안은 원소가 1,677만 개예요. 층마다
이런 표를 만들어 곱할 수는 없어요.

다행히 그럴 필요가 없어요. 우리가 원하는 건 언제나 **손실 하나**에 대한
그래디언트예요. 손실은 숫자 하나죠. 그래서 뒤에서부터 "손실을 이 층의
출력으로 미분한 것"이라는 **벡터 하나**만 넘겨받아, 그걸 "손실을 이
층의 입력으로 미분한 것"이라는 벡터로 바꿔 앞으로 넘기면 돼요. 표 전체가
아니라 벡터만 오가요.

그 "뒤에서 넘겨받는 벡터"에 이름을 붙일게요.

$$
\boldsymbol{\delta} = \frac{\partial L}{\partial \mathbf{z}}
$$

$\boldsymbol{\delta}$(델타)는 **"이 층의 출력 $\mathbf{z}$의 각 원소를
조금 키우면 손실이 얼마나 변하는가"**를 모은 벡터예요. $\mathbf{z}$와
모양이 같아요.

## 모양을 맞추면 식이 나와요

이제 이 장의 핵심이에요. 규칙 하나가 모든 것을 정리해 줘요.

**그래디언트의 모양은 원래 값의 모양과 같아요.**

18장의 끝에서 한 말이에요. 가중치가 $2 \times 3$ 행렬이면 그
그래디언트도 $2 \times 3$이에요. 원소마다 "이것을 조금 키우면 손실이
얼마나 변하는가"가 하나씩 있어야 하니까요.

이 규칙을 알면 식을 외울 필요가 없어요. **재료의 모양과 답의 모양을
맞추면 곱하는 방법이 하나로 정해져요.** 입력이 3개, 출력이 2개인 층으로
해 볼게요. 가진 재료는 $\boldsymbol{\delta}$(원소 2개), $\mathbf{x}$(원소
3개), $\mathbf{W}$($2 \times 3$)예요.

![가진 재료 δ, x, W의 모양과, 답 셋의 모양. 모양을 맞추면 δ, W의 전치 곱하기 δ, δ 곱하기 x의 전치가 나온다](../images/ch21/shapes.svg)

**편향.** $\frac{\partial L}{\partial \mathbf{b}}$는 $\mathbf{b}$와 같은
모양, 원소 2개여야 해요. $\boldsymbol{\delta}$가 딱 그 모양이에요.

$$
\frac{\partial L}{\partial \mathbf{b}} = \boldsymbol{\delta}
$$

$z_i = \ldots + b_i$이니 $b_i$를 1 키우면 $z_i$도 1 커져요. 기울기가
1이라 그대로예요.

**입력.** $\frac{\partial L}{\partial \mathbf{x}}$는 원소 3개여야 해요.
$\boldsymbol{\delta}$(2개)에 $\mathbf{W}$를 곱해서 3개를 만들려면,
$\mathbf{W}$를 눕혀서 $3 \times 2$로 만든 다음 곱하는 수밖에 없어요.

$$
\frac{\partial L}{\partial \mathbf{x}} = \mathbf{W}^\top \boldsymbol{\delta}
$$

**가중치.** $\frac{\partial L}{\partial \mathbf{W}}$는 $2 \times 3$
표여야 해요. 원소 2개짜리와 3개짜리로 $2 \times 3$ 표를 만드는 방법은
세로로 세운 것과 가로로 눕힌 것을 곱하는 거예요.

$$
\frac{\partial L}{\partial \mathbf{W}} = \boldsymbol{\delta} \, \mathbf{x}^\top
$$

이 곱을 **바깥곱**(outer product)이라고 해요. [13장](../part2/ch13_tensors_and_broadcasting.md)에서 `(3, 1)`과
`(4,)`를 곱해 곱셈표를 만든 것이 이거였어요. 표의 $i$행 $j$열에
$\delta_i \times x_j$가 들어가요.

### 모양만 맞는 게 아니에요

모양이 맞는다고 식이 옳은 건 아니죠. 원소 하나씩 따져서 확인할게요.
18장의 두 규칙만 쓰면 돼요. 길을 따라서는 곱하고, 길이 여러 갈래면
더해요.

![왼쪽은 입력 x₂에서 z₁과 z₂ 둘 다로 가는 화살표, 오른쪽은 가중치 w₁₂가 z₁에만 닿는 화살표](../images/ch21/fan_out.svg)

- **가중치 $w_{ij}$**는 $z_i$ 하나에만 쓰여요. 길이 하나예요.
  $z_i = \ldots + w_{ij} x_j + \ldots$이니 $w_{ij}$를 키우면 $z_i$는
  $x_j$만큼 커져요. 16장에서 본 $\frac{dz}{dw} = x$예요. 거기에
  $\delta_i$를 곱해서 $\delta_i x_j$. 바깥곱의 $i$행 $j$열이에요.
- **입력 $x_j$**는 모든 $z_i$에 쓰여요. 길이 출력의 수만큼 갈라져요.
  $z_i$로 가는 길의 기울기는 $w_{ij}$이고, 거기에 $\delta_i$를 곱해서
  길마다 $\delta_i w_{ij}$. 전부 더하면 $\sum_i \delta_i w_{ij}$예요.
  $\mathbf{W}$의 $j$번째 **열**과 $\boldsymbol{\delta}$의 내적이죠.
  $\mathbf{W}^\top \boldsymbol{\delta}$의 $j$번째 원소예요.

전치가 붙는 이유가 이거예요. 앞으로 갈 때는 $\mathbf{W}$의 **행**이
입력들을 모아 출력 하나를 만들었어요. 거꾸로 올 때는 $\mathbf{W}$의
**열**이 출력들의 그래디언트를 모아 입력 하나의 그래디언트를 만들어요.
같은 화살표를 반대 방향으로 따라가는 거예요.

### 손으로 계산해 봐요

숫자를 넣어 볼게요.

$$
\mathbf{W} = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \end{bmatrix}, \quad
\mathbf{x} = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}, \quad
\mathbf{b} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}
$$

**앞으로.** $\mathbf{z} = \mathbf{W}\mathbf{x} + \mathbf{b} = (3, 7) +
(0, 1) = (3, 8)$

손실은 정답 $\mathbf{t} = (1, 5)$와의 차이를 제곱해서 더하고 반으로
나눈 것으로 할게요. 그러면 $\boldsymbol{\delta} = \mathbf{z} - \mathbf{t}
= (2, 3)$이에요. 15장에서 본 "예측 빼기 정답"이에요. 반으로 나눈 건
미분할 때 나오는 2를 없애려는 흔한 요령이에요.

**뒤로.**

- $\frac{\partial L}{\partial \mathbf{b}} = (2, 3)$
- $\frac{\partial L}{\partial \mathbf{x}} = \mathbf{W}^\top
  \boldsymbol{\delta}$. $\mathbf{W}$의 열마다 $(2, 3)$과 내적해요.
  $(1 \times 2 + 0 \times 3, \; 2 \times 2 + 1 \times 3, \; 0 \times 2 +
  3 \times 3) = (2, 7, 9)$
- $\frac{\partial L}{\partial \mathbf{W}} = \boldsymbol{\delta} \,
  \mathbf{x}^\top$. $\boldsymbol{\delta}$의 원소마다 $\mathbf{x} =
  (1, 1, 2)$를 곱해 한 행씩 만들어요.

$$
\begin{bmatrix} 2 \\ 3 \end{bmatrix} \begin{bmatrix} 1 & 1 & 2 \end{bmatrix}
= \begin{bmatrix} 2 & 2 & 4 \\ 3 & 3 & 6 \end{bmatrix}
$$

<div class="run-cell">

```python
{{#include ../../../examples/ch21/layer_gradients.py}}
```

```text
{{#include ../output/ch21/layer_gradients.txt}}
```

</div>

이 식들이 정말 맞는지는 14장부터 써 온 방법으로 확인해요. 가중치를
하나씩 건드려 보고 손실이 변한 비율을 재는 거예요.

<div class="run-cell">

```python
{{#include ../../../examples/ch21/check_gradients.py}}
```

```text
{{#include ../output/ch21/check_gradients.txt}}
```

</div>

여섯 개의 가중치와 세 개의 입력을 하나씩 건드려서 잰 값이 식으로 구한
것과 같아요. 이런 확인을 **그래디언트 검사**(gradient check)라고 불러요.
미분을 직접 구현했을 때는 꼭 해 봐야 하는 일이에요.

이 검사가 왜 실제 학습에는 못 쓰이는지도 보여요. 가중치마다 손실을 두
번씩 다시 계산했어요. 가중치가 11만 개면 22만 번이에요. 식을 쓰면 행렬
연산 두 번이고요.

## 배치일 때

12장에서 데이터를 행으로 쌓아 한꺼번에 계산했어요.
$\mathbf{Z} = \mathbf{X}\mathbf{W}^\top + \mathbf{b}$였죠. 거꾸로 올 때도
한꺼번에 해요. 뒤에서 넘겨받는 것은 이제 $\mathbf{Z}$와 같은 모양의
행렬이에요. 식은 다시 모양이 정해 줘요.

| 구하려는 것 | 답의 모양 | 식 |
|---|---|---|
| $\frac{\partial L}{\partial \mathbf{W}}$ | `(출력, 입력)` | $\boldsymbol{\Delta}^\top \mathbf{X}$ |
| $\frac{\partial L}{\partial \mathbf{b}}$ | `(출력,)` | $\boldsymbol{\Delta}$를 세로로 더한 것 |
| $\frac{\partial L}{\partial \mathbf{X}}$ | `(데이터, 입력)` | $\boldsymbol{\Delta} \mathbf{W}$ |

$\boldsymbol{\Delta}$는 데이터마다의 $\boldsymbol{\delta}$를 행으로 쌓은
것이에요. 가중치는 모든 데이터가 함께 쓰니, 데이터마다의 몫을 더해요.
$\boldsymbol{\Delta}^\top \mathbf{X}$가 그 더하기를 한 번에 해 줘요.

<div class="run-cell">

```python
{{#include ../../../examples/ch21/batch_gradients.py}}
```

```text
{{#include ../output/ch21/batch_gradients.txt}}
```

</div>

마지막 줄이 그걸 확인해요. 데이터 한 줄마다 바깥곱을 구해서 더한 것과
행렬곱 한 번이 같아요.

슬라이더를 움직여서 모양이 어떻게 맞물리는지 보세요.

<div class="interactive-figure" data-figure="ch21_shapes"></div>

## 활성화 함수를 지날 때

층 뒤에는 활성화 함수가 붙어요. $\mathbf{a} = f(\mathbf{z})$예요. 위에서
본 대로 원소별 함수의 야코비안은 대각선뿐이에요. 대각선뿐인 표를 곱하는
건 **같은 자리끼리 곱하는 것**과 같아요.

$$
\frac{\partial L}{\partial \mathbf{z}} = \frac{\partial L}{\partial \mathbf{a}} \odot f'(\mathbf{z})
$$

$\odot$는 13장에서 본 같은 자리끼리의 곱이에요. ReLU라면 $f'$가 0 아니면
1이니, **앞으로 갈 때 양수였던 자리만 그래디언트를 통과시키고 나머지는
0으로 막아요.** 16장의 칸 하나에서 한 일을 벡터 전체에 한꺼번에 한
거예요.

## 층에 거꾸로 가는 길을 달아요

이제 12장의 `Linear` 클래스에 메서드 하나를 더할 수 있어요. 뒤에서 온
그래디언트를 받아서, 자기 가중치의 그래디언트를 구해 두고, 앞 층에
넘겨줄 그래디언트를 돌려주는 `backward`예요.

![층 하나를 지나는 두 방향. 앞으로는 x가 들어가 z가 나오고, 뒤로는 δ가 들어와 W의 전치 곱하기 δ가 나가며, 아래로 가중치와 편향의 그래디언트가 나온다](../images/ch21/layer_flow.svg)

<div class="run-cell">

```python
{{#include ../../../examples/ch21/linear_backward.py}}
```

```text
{{#include ../output/ch21/linear_backward.txt}}
```

</div>

`backward`는 세 줄이에요. 이 장의 식 세 개가 한 줄씩이에요.

눈여겨볼 것은 `forward`에 생긴 한 줄이에요. `self.inputs = inputs`.
가중치의 그래디언트 $\boldsymbol{\Delta}^\top \mathbf{X}$를 구하려면
앞으로 갈 때 받았던 입력 $\mathbf{X}$가 필요해요. 그래서 **앞으로 갈 때
기억해 뒀다가 뒤로 올 때 써요.** 신경망을 학습시킬 때 메모리가 많이
드는 이유가 이거예요. 모든 층이 자기가 받은 입력을 들고 있어야 해요.

그래디언트를 구해서 한 걸음 가니 손실이 44.2에서 31.6으로 줄었어요.

## 딥러닝 어디에 쓰이나

**`.grad`의 모양은 매개변수의 모양과 같아요.** PyTorch에서
`layer.weight.shape`가 `(128, 784)`이면 `layer.weight.grad.shape`도
`(128, 784)`예요. 이 장의 규칙 그대로예요. 그래디언트의 모양이 이상하면
어딘가 잘못된 거예요.

**프레임워크는 야코비안을 만들지 않아요.** 연산마다 "뒤에서 온 벡터를
받아 앞으로 넘길 벡터를 돌려주는 함수"를 갖고 있어요. 방금 만든
`backward`가 그런 함수예요. 22장에서 이 조각들을 이어 붙여 신경망
전체를 미분해요.

**전치가 나오는 곳에서 이 장을 떠올리면 돼요.** 논문에서 역전파의 식에
$\mathbf{W}^\top$가 나오면, "앞으로 갈 때 쓴 화살표를 거꾸로 따라가는
중이구나" 하고 읽으면 돼요.

## 세 줄 요약

<!-- ANCHOR: summary -->

- 입력도 출력도 여럿인 함수의 편미분을 모은 표가 야코비안이에요. 선형
  층의 야코비안은 $\mathbf{W}$이고, 원소별 함수의 야코비안은 대각선뿐이에요.
- 그래디언트의 모양은 원래 값의 모양과 같아요. 이 규칙으로 모양을 맞추면
  $\frac{\partial L}{\partial \mathbf{b}} = \boldsymbol{\delta}$,
  $\frac{\partial L}{\partial \mathbf{x}} = \mathbf{W}^\top \boldsymbol{\delta}$,
  $\frac{\partial L}{\partial \mathbf{W}} = \boldsymbol{\delta} \mathbf{x}^\top$가
  나와요.
- 층은 앞으로 갈 때 받은 입력을 기억해 뒀다가, 뒤로 올 때 그것으로
  가중치의 그래디언트를 구해요.

<!-- ANCHOR_END: summary -->

## 연습 문제

풀이는 [부록 D](../appendix/d_solutions.md#21장-벡터와-행렬의-미분)에 있어요.

1. $\mathbf{W} = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix}$이고
   $\boldsymbol{\delta} = (1, -1)$일 때 $\frac{\partial L}{\partial
   \mathbf{x}}$를 구해 보세요.
2. 같은 층에서 $\mathbf{x} = (4, 5)$였다면 $\frac{\partial L}{\partial
   \mathbf{W}}$는 무엇인가요?
3. 가중치의 모양이 `(128, 784)`인 층이 있어요. 가중치의 그래디언트, 편향의
   그래디언트, 그리고 데이터 32개를 넣었을 때 앞 층에 넘겨줄 그래디언트의
   모양은 각각 무엇인가요?
4. 첫 번째 움직이는 그림에서 "원소별 ReLU"를 고르고 입력 하나를 음수로
   만들어 보세요. 그 입력을 건드리면 출력이 어떻게 되나요? 표에서는
   그것이 어떻게 보이나요?
