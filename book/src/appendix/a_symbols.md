# 부록 A. 기호 사전과 그리스 문자 표

책에 나온 기호를 모았어요. 읽다가 "이게 뭐였지?" 싶을 때 찾아보세요.
오른쪽 칸은 그 기호가 처음 나오거나 자세히 다뤄지는 장이에요.

같은 글자가 여러 뜻으로 쓰이는 경우가 있어요. $\sigma$가 그렇고, $L$, $T$,
$s$, $z$도 그래요. 수학의 오랜 관례라 어쩔 수 없어요. 앞뒤 문맥을 보면
구분돼요.

## 그리스 문자

| 글자 | 이름 | 이 책에서의 쓰임 | 장 |
|---|---|---|---|
| $\alpha$ | 알파 | 학습률이나 섞는 비율로 흔히 쓰는 글자 | [1장](../part1/ch01_notation.md) |
| $\beta$ | 베타 | 모멘텀과 Adam의 계수. 정규화 층에서 더하는 수 | [20장](../part3/ch20_sgd_momentum_adam.md), [29장](../part5/ch29_initialization_and_normalization.md) |
| $\gamma$ | 감마 | 정규화 층에서 곱하는 수 | [29장](../part5/ch29_initialization_and_normalization.md) |
| $\delta, \Delta$ | 델타 | 변화량. $\Delta W$는 가중치의 변화 | [1장](../part1/ch01_notation.md), [35장](../part6/ch35_rank_and_low_rank.md) |
| $\epsilon$ | 엡실론 | 아주 작은 수. 0으로 나누기를 막을 때 | [1장](../part1/ch01_notation.md), [20장](../part3/ch20_sgd_momentum_adam.md) |
| $\eta$ | 에타 | 학습률 | [19장](../part3/ch19_loss_and_gradient_descent.md) |
| $\theta$ | 세타 | 신경망의 매개변수 전부 | [3장](../part1/ch03_functions.md) |
| $\lambda$ | 람다 | 규제의 세기 | [30장](../part6/ch30_regularization.md) |
| $\mu$ | 뮤 | 평균, 기댓값 | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $\pi$ | 파이 | 원주율 3.14… | [5장](../part1/ch05_angles_and_trigonometry.md) |
| $\sigma$ | 시그마 | 시그모이드 함수, 표준편차, 특잇값. 문맥으로 구분해요 | [6장](../part1/ch06_activation_functions.md), [24장](../part4/ch24_random_variables_and_distributions.md), [35장](../part6/ch35_rank_and_low_rank.md) |
| $\Sigma$ | 대문자 시그마 | 공분산 행렬. 합 기호 $\sum$과 같은 글자 | [25장](../part4/ch25_summarizing_data.md) |
| $\tau$ | 타우 | 온도로 쓰는 책도 있어요. 이 책은 $T$로 써요 | [27장](../part4/ch27_information_theory.md) |

## 수와 기본 기호

| 기호 | 읽는 법 | 뜻 | 장 |
|---|---|---|---|
| $\approx$ | 거의 같다 | $\pi \approx 3.14$ | [1장](../part1/ch01_notation.md) |
| $\neq$ | 같지 않다 | 코드의 `!=` | [1장](../part1/ch01_notation.md) |
| $\le, \ge$ | 작거나 같다, 크거나 같다 | 코드의 `<=`, `>=` | [1장](../part1/ch01_notation.md) |
| $\lvert x \rvert$ | 엑스의 절댓값 | 부호를 뗀 크기 | [1장](../part1/ch01_notation.md) |
| $\in$ | 속한다 | $x \in \{0, 1\}$은 "$x$는 0 아니면 1" | [1장](../part1/ch01_notation.md) |
| $\mathbb{R}$ | 실수 | 소수점이 있는 수 전체 | [1장](../part1/ch01_notation.md) |
| $\infty$ | 무한대 | 끝없이 큰 값 | [1장](../part1/ch01_notation.md) |
| $\sum_{i=1}^{n}$ | 시그마, 합 | $i$를 1부터 $n$까지 바꿔 가며 더한다. 반복문 | [1장](../part1/ch01_notation.md) |
| $\prod_{i=1}^{n}$ | 파이, 곱 | 같은 방식으로 곱한다 | [1장](../part1/ch01_notation.md) |
| $x_i$ | 엑스 아이 | $i$번째 $x$. 배열의 인덱스 | [1장](../part1/ch01_notation.md) |
| $\hat{y}$ | 와이 햇 | 예측한 값, 추정한 값 | [1장](../part1/ch01_notation.md), [26장](../part4/ch26_maximum_likelihood.md) |
| $\bar{x}$ | 엑스 바 | 데이터의 평균 | [1장](../part1/ch01_notation.md), [25장](../part4/ch25_summarizing_data.md) |
| $e$ | 이 | 자연상수 2.718… | [4장](../part1/ch04_exponents_and_logarithms.md) |
| $\log, \ln$ | 로그 | 지수의 반대. 이 책의 $\log$는 밑이 $e$ | [4장](../part1/ch04_exponents_and_logarithms.md) |
| $\log_2$ | 로그 2 | 밑이 2인 로그. 단위가 비트 | [4장](../part1/ch04_exponents_and_logarithms.md), [27장](../part4/ch27_information_theory.md) |
| $\sin, \cos$ | 사인, 코사인 | 단위원 위의 세로, 가로 좌표 | [5장](../part1/ch05_angles_and_trigonometry.md) |
| $f \circ g$ | 에프 합성 지 | $g$를 먼저, 그 결과에 $f$를 | [3장](../part1/ch03_functions.md) |

## 벡터와 행렬

| 기호 | 읽는 법 | 뜻 | 장 |
|---|---|---|---|
| $\mathbf{v}$ | 굵은 브이 | 벡터. 수를 줄지어 놓은 것 | [7장](../part2/ch07_vectors.md) |
| $\lVert \mathbf{v} \rVert$ | 브이의 노름 | 벡터의 길이 | [7장](../part2/ch07_vectors.md) |
| $\lVert \mathbf{w} \rVert_1, \lVert \mathbf{w} \rVert_2$ | L1 노름, L2 노름 | 절댓값의 합, 제곱의 합의 제곱근 | [30장](../part6/ch30_regularization.md) |
| $\mathbf{a} \cdot \mathbf{b}$ | 에이 닷 비 | 내적. 같은 자리끼리 곱해서 더한다 | [8장](../part2/ch08_dot_product.md) |
| $W$ | 더블유 | 행렬. 보통 가중치 | [9장](../part2/ch09_matrices.md) |
| $W^\top$ | 더블유 트랜스포즈 | 전치. 행과 열을 바꾼 것 | [11장](../part2/ch11_matrix_multiplication.md) |
| $AB$ | 에이 비 | 행렬곱. 모양 $(m, n)(n, k) = (m, k)$ | [11장](../part2/ch11_matrix_multiplication.md) |
| $\odot$ | 동그라미 점 | 같은 자리끼리 곱하기 | [13장](../part2/ch13_tensors_and_broadcasting.md), [28장](../part5/ch28_digit_classifier.md) |
| $(N, D)$ | 엔 콤마 디 | 배열의 모양. 행 $N$개, 열 $D$개 | [12장](../part2/ch12_one_layer.md), [13장](../part2/ch13_tensors_and_broadcasting.md) |
| $\sigma_i \mathbf{u}_i \mathbf{v}_i^\top$ | 시그마 유 브이 트랜스포즈 | 특잇값 분해의 조각 하나 | [35장](../part6/ch35_rank_and_low_rank.md) |

## 미분과 적분

| 기호 | 읽는 법 | 뜻 | 장 |
|---|---|---|---|
| $f'(x)$ | 에프 프라임 엑스 | 도함수. 그 자리의 기울기 | [14장](../part3/ch14_rate_of_change.md) |
| $\frac{dy}{dx}$ | 디와이 디엑스 | $x$를 조금 바꿀 때 $y$가 바뀌는 비율 | [14장](../part3/ch14_rate_of_change.md) |
| $\lim_{h \to 0}$ | 리미트 | $h$가 0에 다가갈 때 다가가는 값 | [14장](../part3/ch14_rate_of_change.md) |
| $\frac{\partial f}{\partial x}$ | 라운드 에프 라운드 엑스 | 편미분. 다른 변수는 그대로 두고 $x$만 움직인다 | [18장](../part3/ch18_partial_derivatives_and_gradients.md) |
| $\nabla f$ | 델 에프, 그래디언트 | 편미분을 모은 벡터. 가장 가파른 오르막 | [18장](../part3/ch18_partial_derivatives_and_gradients.md) |
| $\int_a^b f(x)\,dx$ | 인테그랄 | $a$부터 $b$까지 잘게 쪼개 더한 것. 넓이 | [17장](../part3/ch17_integration.md) |
| $\leftarrow$ | 대입 | $w \leftarrow w - \eta g$: 오른쪽을 계산해 왼쪽에 넣는다 | [7장](../part2/ch07_vectors.md), [19장](../part3/ch19_loss_and_gradient_descent.md) |
| $\arg\max_\theta$ | 아그맥스 | 가장 크게 만드는 $\theta$ | [26장](../part4/ch26_maximum_likelihood.md) |

## 확률과 통계

| 기호 | 읽는 법 | 뜻 | 장 |
|---|---|---|---|
| $P(A)$ | 피 에이 | 사건 $A$의 확률 | [23장](../part4/ch23_probability_basics.md) |
| $P(A, B)$ | 피 에이 콤마 비 | 둘 다 일어날 확률 | [23장](../part4/ch23_probability_basics.md) |
| $P(A \mid B)$ | 피 에이 기븐 비 | $B$일 때 $A$의 확률 | [23장](../part4/ch23_probability_basics.md) |
| $X$ | 대문자 엑스 | 확률변수. 무작위로 정해지는 숫자 | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $E[X], \mathbb{E}[X]$ | 엑스의 기댓값 | 값에 확률을 곱해 더한 것 | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $\mathrm{Var}[X]$ | 엑스의 분산 | 평균에서 벗어난 거리의 제곱의 기댓값 | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $X \sim \mathcal{N}(\mu, \sigma^2)$ | 엑스는 정규분포를 따른다 | 평균 $\mu$, 분산 $\sigma^2$ | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $p(x)$ | 피 엑스 | 확률 밀도. 넓이가 확률 | [24장](../part4/ch24_random_variables_and_distributions.md) |
| $s, s^2$ | 에스 | 데이터의 표준편차와 분산 | [25장](../part4/ch25_summarizing_data.md) |
| $\mathrm{Cov}(x, y)$ | 공분산 | 두 값이 함께 움직이는 정도 | [25장](../part4/ch25_summarizing_data.md) |
| $r$ | 아르 | 상관계수. $-1$부터 $1$ | [25장](../part4/ch25_summarizing_data.md) |
| $L(\theta)$ | 엘 세타 | 가능도, 또는 손실. 문맥으로 구분해요 | [3장](../part1/ch03_functions.md), [26장](../part4/ch26_maximum_likelihood.md) |
| $H(p)$ | 에이치 피 | 엔트로피 | [27장](../part4/ch27_information_theory.md) |
| $H(p, q)$ | 에이치 피 큐 | 교차 엔트로피 | [27장](../part4/ch27_information_theory.md) |
| $D_{\mathrm{KL}}(p \,\|\, q)$ | 케이엘 피 큐 | KL 발산 | [27장](../part4/ch27_information_theory.md) |

## 딥러닝

| 기호 | 읽는 법 | 뜻 | 장 |
|---|---|---|---|
| $\mathbf{x}, \mathbf{y}$ | 엑스, 와이 | 입력과 정답 | [0장](../ch00_introduction.md), [1장](../part1/ch01_notation.md) |
| $\mathbf{w}, b$ | 더블유, 비 | 가중치와 편향 | [0장](../ch00_introduction.md), [1장](../part1/ch01_notation.md) |
| $z$ | 제트 | 활성화 함수에 들어가기 전의 값. 로짓 | [12장](../part2/ch12_one_layer.md), [34장](../part6/ch34_language_model_probabilities.md) |
| $\sigma(x)$ | 시그마 엑스 | 시그모이드 함수 | [6장](../part1/ch06_activation_functions.md) |
| $\mathrm{softmax}$ | 소프트맥스 | 점수를 확률로 바꾸는 함수 | [6장](../part1/ch06_activation_functions.md) |
| $N$ | 엔 | 데이터의 수, 배치의 크기 | [12장](../part2/ch12_one_layer.md) |
| $T$ | 티 | 온도. 또는 토큰의 수, 전체 걸음 수 | [27장](../part4/ch27_information_theory.md), [31장](../part6/ch31_stabilizing_training.md), [32장](../part6/ch32_embeddings_and_attention.md) |
| $Q, K, V$ | 큐, 케이, 브이 | 어텐션의 쿼리, 키, 값 | [32장](../part6/ch32_embeddings_and_attention.md) |
| $d, d_k$ | 디 | 벡터의 차원 | [32장](../part6/ch32_embeddings_and_attention.md) |
| $PE_{(pos, i)}$ | 피이 | 위치 인코딩 | [33장](../part6/ch33_transformer_block.md) |
| $s, z, q$ | 에스, 제트, 큐 | 양자화의 눈금 간격, 영점, 칸 번호 | [36장](../part6/ch36_precision_and_quantization.md) |

## 코드에서의 이름

본문의 코드는 약어를 쓰지 않아요. 수식의 글자와 코드의 이름은 이렇게
짝지어져요.

| 수식 | 코드 |
|---|---|
| $\eta$ | `learning_rate` |
| $\nabla L$, $g$ | `gradient` |
| $\mu$, $\sigma$ | `mean`, `deviation` |
| $\lambda$ | `strength`, `decay` |
| $T$ | `temperature` |
| $W$, $b$ | `weight`, `bias` |
| $\hat{y}$ | `prediction` |
