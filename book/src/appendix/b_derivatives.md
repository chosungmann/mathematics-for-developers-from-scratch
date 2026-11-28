# 부록 B. 미분 공식표

책에 나온 미분 공식을 모았어요. 유도는 본문에 있고, 여기는 찾아보는
자리예요. 이 표의 공식은 모두 테스트가 수치 미분과 견줘 확인해요.

## 정의와 읽는 법

$$
f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}
$$

"$x$를 아주 조금 움직였을 때 $f$가 움직이는 비율"이에요. 그 자리의 기울기예요
([14장](../part3/ch14_rate_of_change.md)). $\frac{df}{dx}$라고도 써요.

코드로 어림할 때는 가운데 차분을 써요.

```python
slope = (f(x + h) - f(x - h)) / (2 * h)
```

## 기본 규칙

[15장](../part3/ch15_differentiation_rules.md)에서 다뤘어요. $c$와 $n$은 상수예요.

| 함수 | 도함수 |
|---|---|
| $c$ | $0$ |
| $x^n$ | $n x^{n-1}$ |
| $c \, f(x)$ | $c \, f'(x)$ |
| $f(x) + g(x)$ | $f'(x) + g'(x)$ |
| $f(x) \, g(x)$ | $f'(x) \, g(x) + f(x) \, g'(x)$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $\frac{1}{x}$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |

## 활성화 함수

[15장](../part3/ch15_differentiation_rules.md)와 [16장](../part3/ch16_chain_rule.md)에서 다뤘어요.

| 함수 | 도함수 | 가장 큰 값 |
|---|---|---|
| 시그모이드 $\sigma(x) = \frac{1}{1 + e^{-x}}$ | $\sigma(x) \, (1 - \sigma(x))$ | 0.25 |
| $\tanh(x)$ | $1 - \tanh^2(x)$ | 1 |
| ReLU $\max(0, x)$ | $x > 0$이면 1, 아니면 0 | 1 |

## 연쇄 법칙

함수를 이어 붙였으면 기울기를 곱해요([16장](../part3/ch16_chain_rule.md)).

$$
\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx}
$$

| 함수 | 도함수 |
|---|---|
| $f(g(x))$ | $f'(g(x)) \, g'(x)$ |
| $(ax + b)^2$ | $2a(ax + b)$ |
| $e^{g(x)}$ | $e^{g(x)} \, g'(x)$ |
| $\ln g(x)$ | $\frac{g'(x)}{g(x)}$ |

## 입력이 여럿일 때

[18장](../part3/ch18_partial_derivatives_and_gradients.md)에서 다뤘어요.

- **편미분** $\frac{\partial f}{\partial x}$: 다른 변수는 상수로 보고 $x$로만
  미분해요.
- **그래디언트** $\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right)$:
  편미분을 모은 벡터예요. 가장 가파른 오르막을 가리켜요.
- **길이 여럿이면 더해요.** $x$가 $u$와 $v$ 두 길로 $L$에 닿으면

$$
\frac{\partial L}{\partial x} = \frac{\partial L}{\partial u}\frac{\partial u}{\partial x} + \frac{\partial L}{\partial v}\frac{\partial v}{\partial x}
$$

## 역전파의 국소 규칙

계산 그래프의 마디마다, 뒤에서 온 그래디언트 $g$를 앞으로 어떻게 넘기는지예요
([22장](../part3/ch22_backpropagation.md)).

| 연산 | 앞으로 넘기는 것 |
|---|---|
| $c = a + b$ | $a$에 $g$, $b$에 $g$ (그대로) |
| $c = a \times b$ | $a$에 $g \times b$, $b$에 $g \times a$ (상대의 값을 곱해서) |
| $c = a^2$ | $a$에 $g \times 2a$ |
| $c = \max(0, a)$ | $a > 0$이면 $g$, 아니면 0 |
| $c = a + f(a)$ (잔차 연결, [33장](../part6/ch33_transformer_block.md)) | $a$에 $g \times (1 + f'(a))$ |

## 층 하나의 그래디언트

$Z = XW^\top + b$이고, 뒤에서 온 그래디언트가 $G = \frac{\partial L}{\partial Z}$일
때예요([21장](../part3/ch21_vector_and_matrix_derivatives.md)). 모양은 $X$가 $(N, D)$, $W$가 $(M, D)$, $G$가 $(N, M)$이에요.

| 구하는 것 | 식 | 모양 |
|---|---|---|
| $\frac{\partial L}{\partial W}$ | $G^\top X$ | $(M, D)$ |
| $\frac{\partial L}{\partial b}$ | $G$의 열마다의 합 | $(M,)$ |
| $\frac{\partial L}{\partial X}$ | $G W$ | $(N, D)$ |

그래디언트의 모양은 늘 원래 값의 모양과 같아요.

## 손실의 그래디언트

| 손실 | 무엇으로 미분하나 | 그래디언트 | 장 |
|---|---|---|---|
| 평균 제곱 오차 $\frac{1}{N}\sum (\hat{y}_i - y_i)^2$ | 예측 $\hat{y}_i$ | $\frac{2}{N}(\hat{y}_i - y_i)$ | [19장](../part3/ch19_loss_and_gradient_descent.md) |
| 시그모이드 + 이진 교차 엔트로피 | 시그모이드에 들어가는 값 $z$ | $p - y$ | [26장](../part4/ch26_maximum_likelihood.md) |
| 소프트맥스 + 교차 엔트로피 | 소프트맥스에 들어가는 점수 $\mathbf{z}$ | $\mathbf{p} - \mathbf{y}$ | [26장](../part4/ch26_maximum_likelihood.md) |
| 위의 것을 $N$장에 대해 평균 | 점수 $Z$ | $\frac{P - Y}{N}$ | [28장](../part5/ch28_digit_classifier.md) |
| L2 벌점 $\lambda \sum w^2$ | 가중치 $w$ | $2 \lambda w$ | [30장](../part6/ch30_regularization.md) |

## 갱신하는 식

| 방법 | 식 | 장 |
|---|---|---|
| 경사 하강법 | $w \leftarrow w - \eta \, g$ | [19장](../part3/ch19_loss_and_gradient_descent.md) |
| 모멘텀 | $v \leftarrow \beta v + g$, $\; w \leftarrow w - \eta \, v$ | [20장](../part3/ch20_sgd_momentum_adam.md) |
| 가중치 감쇠 | $w \leftarrow (1 - 2\eta\lambda)\, w - \eta \, g$ | [30장](../part6/ch30_regularization.md) |
| 그래디언트 클리핑 | $g \leftarrow g \times \min\left(1, \frac{c}{\lVert g \rVert}\right)$ | [31장](../part6/ch31_stabilizing_training.md) |
