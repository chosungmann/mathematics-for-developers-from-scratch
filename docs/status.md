# 진행 상황

세션을 시작할 때 이 문서를 먼저 읽고, 장을 끝낼 때마다 갱신합니다.

## 다음에 할 일

**2026년판(딥러닝 편)의 원고를 모두 썼습니다**(2026-11-28). 0장부터
36장까지와 부록 A~E가 목차에 연결되어 있고, 빈 링크는 없습니다.

남은 일은 저자의 몫입니다. 아래 "저자가 확인할 것"을 보세요. 원고를 고칠
때는 지금까지와 같은 절차(예제 → 테스트 → 출력 생성 → 브라우저 확인)를
따릅니다. 새 편을 시작할 때는 `docs/next_edition.md`의 후보에서 고르고,
제안서를 먼저 고칩니다.

저자는 묻지 말고 처음부터 끝까지 계획대로 진행하라고 했습니다(2026-11-28).
장을 끝낼 때마다 커밋하고 푸시한 뒤 다음 장으로 넘어갑니다.

## 쓴 장

| 장 | 날짜 | 예제 | 움직이는 그림 | 비고 |
|---|---|---|---|---|
| 0. 들어가며 | 2026-11-28 | `network`, `error`, `search` | `ch00_network`, `ch00_error` | XOR을 계산하는 2-2-1 신경망. 가중치는 손으로 정함 |
| 1. 기호 읽는 법 | 2026-11-28 | `subscripts`, `sum_as_loop`, `product_as_loop`, `mean_squared_error`, `neuron` | `ch01_sigma` | 평균 제곱 오차를 읽고 코드로 옮김. NumPy 없이 리스트만 씀 |
| 2. 수와 컴퓨터의 수 | 2026-11-28 | `surprise`, `precision`, `bits`, `special`, `compare`, `epsilon` | `ch02_float16` | NumPy가 처음 나옴(여러 크기의 부동소수점을 쓰려고). 경고를 내는 NumPy 연산은 피하고 파이썬의 `float`로 `inf`와 `nan`을 보임 |
| 3. 함수 | 2026-11-28 | `function_call`, `slope`, `parabola`, `compose`, `plot_composition` | `ch03_line`, `ch03_parabola`, `ch03_compose` | 직선끼리의 합성은 직선이라는 것으로 활성화 함수의 필요를 보임. 매개변수 θ와 손실 함수 L(θ) 표기를 소개 |
| 4. 지수와 로그 | 2026-11-28 | `powers`, `growth`, `euler`, `logarithm`, `log_rules`, `underflow`, `log_sum_exp` | `ch04_exp_log`, `ch04_underflow` | 언더플로와 log-sum-exp까지 다룸. `math.exp`는 넘치면 오류를 내므로 `try`로 잡아 보임 |
| 5. 각도와 삼각함수 | 2026-11-28 | `radians`, `unit_circle`, `plot_waves`, `frequency`, `cosine_schedule` | `ch05_circle_wave`, `ch05_wave` | 삼각형이 아니라 단위원으로 정의. 코사인 유사도(8장), 위치 인코딩(33장), 코사인 스케줄(31장)을 예고 |
| 6. 딥러닝의 단골 함수 | 2026-11-28 | `sigmoid`, `plot_activations`, `saturation`, `softmax`, `softmax_stable` | `ch06_activations`, `ch06_softmax` | 수치 미분으로 포화를 보임(14장의 예고). GELU는 자바스크립트에 erf가 없어 근사식으로 그리고, 테스트가 `math.erf`와 대조 |
| 7. 벡터 | 2026-11-28 | `array_basics`, `add_and_scale`, `norm`, `image_as_vector`, `update_step` | `ch07_addition`, `ch07_scale` | NumPy 배열을 정식으로 소개. 경사 하강법의 한 걸음을 벡터 연산으로 미리 보임 |
| 8. 내적 | 2026-11-28 | `dot_product`, `geometric`, `cosine_similarity`, `word_vectors`, `projection`, `pattern_detector` | `ch08_dot`, `ch08_projection` | 두 정의가 같다는 것은 증명하지 않고 한 경우로 납득시킨 뒤 난수 200쌍으로 테스트. 단어 벡터는 손으로 지어낸 것임을 본문에 밝힘 |
| 9. 행렬 | 2026-11-28 | `matrix_basics`, `matrix_vector`, `shape_error`, `column_view`, `network_layer`, `embedding_lookup` | `ch09_matrix_vector` | 행의 눈과 열의 눈을 모두 소개(열의 눈은 10장의 준비). 0장의 신경망을 행렬로 다시 계산 |
| 10. 행렬은 공간을 변형하는 함수다 | 2026-11-28 | `basis_vectors`, `gallery`, `rotation`, `plot_shear`, `collapse`, `layer_as_transformation` | `ch10_transform` | XOR의 네 점이 가운데 층에서 곱하기·더하기·접기로 옮겨지는 과정을 그림으로 보임. 행렬식은 이름과 "넓이가 몇 배"라는 뜻만 소개(자세한 것은 다음 판) |
| 11. 행렬곱, 전치, 단위행렬 | 2026-11-28 | `product`, `composition`, `shapes`, `identity`, `transpose`, `layers_collapse`, `pairwise` | `ch11_order`, `ch11_entries` | 역행렬은 뜻과 `np.linalg.inv`의 이름만. 되돌리는 행렬은 손으로 적어 출력이 플랫폼에 따라 달라지지 않게 함. E @ E.T로 어텐션의 QKᵀ를 예고 |
| 12. 신경망의 한 층 | 2026-11-28 | `neuron`, `layer`, `batch`, `linear_class`, `parameter_count`, `xor_batch` | `ch12_boundary`, `ch12_shapes` | `Linear` 클래스를 PyTorch와 같은 관례(가중치 모양이 출력 × 입력, `X @ W.T + b`)로 만듦. 28장이 이 클래스에서 출발 |
| 13. 텐서와 브로드캐스팅 | 2026-11-28 | `tensors`, `axis`, `reshape`, `broadcasting`, `pitfall`, `elementwise`, `center` | `ch13_broadcast` | "차원"의 두 뜻을 정리하고 책에서는 "축이 몇 개"로 쓰기로 함. (N, 1) − (N,) 실수를 실행 칸으로 보임. 그림의 규칙은 난수 2000쌍으로 NumPy와 대조 |
| 14. 변화율과 기울기 | 2026-11-28 | `average_rate`, `derivative_of_square`, `plot_tangent`, `linear_approximation`, `step_size`, `descent_preview` | `ch14_secant`, `ch14_zoom` | 극한은 "다가가는 값"으로만 설명. x²의 도함수를 정의에서 손으로 유도. 수치 미분의 간격과 부동소수점 오차. 경사 하강법 열 걸음을 미리 보임 |
| 15. 미분 규칙 | 2026-11-28 | `power_rule`, `polynomial`, `product_rule`, `exponential_and_logarithm`, `activation_derivatives`, `plot_sigmoid_derivative`, `loss_derivative` | `ch15_polynomial`, `ch15_derivative` | 모든 규칙을 수치 미분과 대조하는 테스트. 곱의 법칙은 직사각형으로 설명. 이계도함수는 이름만. 규칙표는 장 끝에 두고 부록 B가 다시 모음 |
| 16. 연쇄 법칙 | 2026-11-28 | `chain_basic`, `sigmoid_derivation`, `neuron_loss`, `one_update`, `vanishing` | `ch16_gears`, `ch16_neuron` | 시그모이드의 도함수를 유도. 칸 하나의 dL/dw를 손으로 계산하고 한 걸음 학습. 국소 기울기와 역전파라는 말을 처음 소개. 갈래가 갈리는 경우(여러 경로의 합)는 18장과 22장으로 미룸 |
| 17. 적분 | 2026-11-28 | `riemann_sum`, `plot_bars`, `integrate`, `fundamental_theorem`, `bell_curve`, `sampling_average` | `ch17_riemann`, `ch17_accumulate` | 적분하는 기술은 다루지 않고 뜻만. 넓이가 확률이라는 것과 종 모양 곡선의 68%, 95%를 수치 적분으로 보임(24장의 준비). 뽑아서 평균 내는 것이 적분을 대신한다는 것으로 미니배치를 예고 |
| 18. 편미분과 그래디언트 | 2026-11-28 | `partial_derivatives`, `mixed_terms`, `gradient`, `step_downhill`, `two_paths`, `line_fit_gradient` | `ch18_slice`, `ch18_gradient` | 그래디언트가 가장 가파른 방향인 까닭을 8장의 내적으로 설명. 여러 길의 기울기는 더한다는 규칙을 소개(22장의 준비). 직선 맞추기의 손실 지형과 그래디언트 |
| 19. 손실 함수와 경사 하강법 | 2026-11-28 | `training_loop`, `plot_loss_curve`, `learning_rates`, `divergence`, `local_minimum`, `saddle` | `ch19_learning_rate`, `ch19_descent` | 직선 맞추기를 끝까지 학습. 포물선에서 걸음마다 (1 − 2η)배가 된다는 것으로 학습률을 분석. 발산이 inf를 거쳐 nan이 되는 것을 실행 칸으로 보임. PyTorch 학습 코드와의 대응(실행 칸 아님) |
| 20. SGD, 모멘텀, Adam | 2026-11-28 | `minibatch_gradient`, `noise_shrinks`, `sgd_loop`, `momentum_by_hand`, `optimizers`, `adam_first_step` | `ch20_minibatch`, `ch20_race` | 세 방법의 비교는 각 방법에 가장 잘 맞는 학습률을 미리 찾아서 정직하게 제시(경사 하강법 112걸음, 모멘텀 61, Adam 66). Adam의 장점을 "가장 빠름"이 아니라 "학습률에 덜 민감함"으로 설명. 모멘텀은 PyTorch와 같은 식(v ← βv + g) |
| 21. 벡터와 행렬의 미분 | 2026-11-28 | `jacobian_of_linear`, `jacobian_kinds`, `layer_gradients`, `check_gradients`, `batch_gradients`, `linear_backward` | `ch21_jacobian`, `ch21_shapes` | 층의 그래디언트 세 식을 "모양을 맞추면 식이 정해진다"로 이끌고, 원소별로 따져 확인한 뒤 수치 미분으로 검사. 12장의 `Linear`에 `backward`를 더함(28장이 이것을 씀) |
| 22. 역전파 완전 해부 | 2026-11-28 | `by_hand`, `value_class`, `use_value`, `accumulate`, `train_xor`, `plot_xor_loss` | `ch22_graph`, `ch22_neuron` | 계산 그래프를 손으로 거꾸로 따라간 뒤 자동 미분 클래스 `Value`를 만들어 0장의 XOR 신경망을 학습. `Value`의 그래디언트는 PyTorch 2.15.0의 값과 대조(`reference/ch22_expected.json`) |
| 23. 확률의 기초 | 2026-11-28 | `dice_frequency`, `two_dice`, `conditional`, `independence`, `bayes_by_counting`, `bayes_rule`, `plot_posterior`, `simulate_screening`, `sentence_probability` | `ch23_frequency`, `ch23_area` | 확률을 넓이로 설명. 조건부 확률은 "세계를 좁힌다". 베이즈 정리는 만 명을 세어 본 뒤 식으로. 표기는 P(A, B)와 P(A \| B). 사전·사후 확률과 가능도라는 이름을 소개(26장의 준비) |
| 24. 확률변수와 분포 | 2026-11-28 | `expectation`, `sample_mean`, `bernoulli`, `categorical`, `normal_density`, `plot_normal_samples`, `shift_and_scale`, `plot_average_of_dice` | `ch24_balance`, `ch24_normal` | 확률변수를 "부를 때마다 다른 값을 돌려주는 함수", 분포를 그 명세서로 설명. 기댓값은 무게중심. 정규분포의 68-95-99.7은 수치 적분으로 확인하고 `math.erf`와 대조. μ + σz, 평균의 표준편차 σ/√n, 중심 극한 정리는 주사위 합의 정확한 분포(`np.convolve`)로 보임 |
| 25. 데이터를 요약하는 통계 | 2026-11-28 | `mean_and_median`, `variance_by_hand`, `sample_variance`, `standardize`, `covariance`, `plot_correlation`, `covariance_matrix`, `standardize_for_descent` | `ch25_outlier`, `ch25_correlation` | 책은 분산을 N으로 나누기로 하고, N − 1(PyTorch의 기본값, `reference/ch25_expected.json`)은 시뮬레이션으로 까닭을 보임. 공분산은 평균까지 그린 사각형의 넓이. 상관계수가 가운데를 맞춘 벡터의 코사인 유사도임을 8장과 연결. 표준화가 손실의 골짜기를 둥글게 한다는 것을 경사 하강법으로 확인 |
| 26. 최대가능도 추정 | 2026-11-28 | `coin_likelihood`, `plot_likelihood`, `log_likelihood`, `binary_cross_entropy`, `cross_entropy`, `fit_normal`, `mse_from_likelihood`, `gradient_of_cross_entropy` | `ch26_coin`, `ch26_fit` | 4부의 마일스톤: 평균 제곱 오차와 교차 엔트로피를 음의 로그 가능도에서 유도하고 코드로 확인. 동전에서 시작해 미분으로 꼭대기를 찾음. 손실의 값과 p − y 그래디언트를 PyTorch와 대조(`reference/ch26_expected.json`) |
| 27. 정보 이론 | 2026-11-28 | `information`, `entropy`, `plot_coin_entropy`, `cross_entropy_and_divergence`, `one_hot`, `temperature`, `match_distribution` | `ch27_distributions`, `ch27_temperature` | 정보량 → 엔트로피 → 교차 엔트로피 → KL 발산 순으로 쌓음. 앞쪽은 비트(스무고개, 부호의 평균 길이), 손실로 돌아올 때 내트로 바꿈. 정답이 원-핫이면 교차 엔트로피가 26장의 손실과 같다는 것으로 이름을 설명. 온도와 2^엔트로피로 34장을 예고. PyTorch와 대조(`reference/ch27_expected.json`) |
| 28. 손글씨 숫자 분류기 | 2026-11-28 | `load_digits`, `plot_samples`, `prepare`, `network`, `forward`, `backward`, `train`, `plot_training`, `mistakes` | `ch28_digits` | UCI의 8×8 손글씨 숫자 1,797장(CC BY 4.0). 64 → 32 → 10 신경망을 NumPy로 만들어 시험용 정확도 97.3%. 학습 전 손실이 log 10 근처인 것, 역전파와 수치 미분의 일치, PyTorch 자동 미분과의 일치(`reference/ch28_expected.json`, 1e-12)를 확인. 그림은 같은 신경망을 자바스크립트로 옮겨 페이지 안에서 학습하고, 그린 숫자의 층별 값을 보임 |
| 29. 초기화와 정규화 층 | 2026-11-28 | `symmetry`, `deep_forward`, `plot_depth`, `variance_rule`, `deep_backward`, `train_deep`, `normalization`, `normalized_depth` | `ch29_depth` | 같은 값으로 시작하면 안 되는 까닭(대칭), 층마다 sqrt(n × 분산 / 2)배가 곱해진다는 것, He 초기화 sqrt(2/n)를 24장의 "분산은 더해진다"에서 유도. 깊이 8인 신경망으로 세 초기화를 비교(0.01과 0.5가 같은 손실 2.3026으로 끝나지만 까닭이 반대임을 테스트로 확인). 배치 정규화와 층 정규화는 PyTorch와 대조(`reference/ch29_expected.json`). 논문 네 편을 열어 확인하고 각주로 인용 |
| 30. 규제 | 2026-11-28 | `overfit_polynomial`, `plot_overfit`, `ridge`, `plot_strength`, `weight_decay_step`, `sparse`, `dropout`, `digits_small` | `ch30_strength` | 점 12개에 9차식을 맞춰 과적합을 보이고(시험 오차 0.91), L2 규제로 0.064까지 낮춤. 가중치 감쇠가 "매 걸음 (1 − 2ηλ)배"임을 유도. L1이 0을 만드는 까닭을 당기는 힘으로 설명하고 여덟 특성 중 다섯을 0으로 만드는 것을 보임. 드롭아웃은 기댓값이 유지됨을 확인. 손글씨 숫자 100장 실험에서는 규제의 효과가 크지 않다는 것을 그대로 적음(90.3% → 92.5%). PyTorch의 `weight_decay`와 `Dropout`을 대조(`reference/ch30_expected.json`) |
| 31. 학습을 안정시키는 기법 | 2026-11-28 | `plot_noisy_bowl`, `schedules`, `plot_schedules`, `train_schedules`, `clipping`, `clip_rescue` | `ch31_schedules` | 잡음 섞인 그릇으로 "큰 학습률은 빨리 가지만 높은 데서 흔들린다"(높이 η / (2 − η))를 보이고 스케줄로 이어 감. 코사인 스케줄을 5장의 단위원으로 설명. 깊은 신경망에서 코사인(0.0587)이 상수(0.1378)보다 낫고, 워밍업의 효과는 이 크기에서는 작다는 것을 그대로 적음. 클리핑은 학습률 2.0에서 죽는 신경망을 살림(2.3026 → 0.172). PyTorch의 `CosineAnnealingLR`, `clip_grad_norm_`과 대조(`reference/ch31_expected.json`). 논문 세 편을 열어 식과 절을 확인 |
| 32. 임베딩과 어텐션 | 2026-11-28 | `embedding`, `attention_by_hand`, `attention`, `scaling`, `causal_mask`, `order_blind`, `plot_attention` | `ch32_attention` | 임베딩은 표에서 줄 꺼내기(9장). 어텐션을 내적·소프트맥스·행렬곱으로 조립하고, 손으로 지은 임베딩과 쿼리·키·값 변환으로 "배를"이 문맥에 따라 과일 쪽, 탈것 쪽으로 고쳐지는 것을 보임(학습된 가중치가 아님을 본문에 밝힘). √d로 나누는 까닭은 29장의 분산 규칙과 27장의 온도로 설명. 인과 마스크, 순서를 모른다는 약점. PyTorch의 `scaled_dot_product_attention`과 대조(`reference/ch32_expected.json`, 1e-12). 논문의 식 (1)과 각주를 확인 |
| 33. 트랜스포머 한 블록 | 2026-11-28 | `parts`, `positional_encoding`, `plot_positional_encoding`, `position_similarity`, `order_matters`, `residual`, `block`, `stack` | `ch33_positions` | 위치 인코딩을 시계의 바늘에 빗대 설명하고, 가까운 위치일수록 벡터가 비슷하며 유사도가 간격에만 달렸음을 보임. 잔차 연결은 22장의 "덧셈은 그래디언트를 그대로 넘긴다"와 1 + f′으로 설명하고 29장의 실험에 넣어 확인(1e-24 → 1.38). 멀티 헤드를 넣은 블록을 네 줄로 만들고, PyTorch의 `TransformerEncoderLayer`에서 꺼낸 가중치로 같은 출력(1e-10, 마스크 포함)이 나오는지 대조(`reference/ch33_expected.json`). 가중치 12d²개 중 3분의 2가 피드포워드 |
| 34. 언어 모델의 확률 | 2026-11-28 | `corpus`, `bigram`, `logits`, `temperature`, `plot_temperature`, `filtering`, `generate`, `perplexity` | `ch34_decoding` | 직접 쓴 문장 16개로 바이그램 언어 모델을 만들어(세는 것이 최대가능도 추정) 로짓, 온도, top-k, top-p, 퍼플렉시티를 실제 분포로 보임. top-p로 뽑으면 말뭉치에 없던 문장이 본 적 있는 조각만으로 나온다는 것을 테스트로 확인. 퍼플렉시티는 e^손실이고 고른 모델에서는 토큰의 수. 동률인 토큰의 순서가 플랫폼마다 달라지지 않게 안정 정렬을 씀. PyTorch와 대조(`reference/ch34_expected.json`). 핵 샘플링 논문을 확인하고 인용 |
| 35. 랭크와 저랭크 근사 | 2026-11-28 | `rank_one`, `rank`, `svd`, `picture`, `plot_low_rank`, `principal_direction`, `lora` | `ch35_low_rank` | 구구단 표(81칸, 숫자 18개)로 랭크 1을 소개하고 10장의 "접히는 변환"과 연결. 특잇값 분해는 구하는 법 없이 읽는 법만. 식으로 그린 64×64 그림을 랭크 1, 4, 16으로 근사. 25장이 예고한 "길게 퍼진 방향"을 찾고 PCA는 이름만. LoRA를 작은 예로 학습(랭크 2면 숫자 128개로 손실 0). 그림은 브라우저에서 야코비 방법으로 특잇값 분해를 하고 NumPy의 값과 소수점 여섯 자리까지 같음. SVD가 든 실행 칸의 출력은 부호에 영향받지 않는 값만 찍음. LoRA 논문의 4.1절을 확인 |
| 36. 정밀도와 양자화 | 2026-11-28 | `model_size`, `float16`, `quantize`, `affine`, `rounding_error`, `plot_errors`, `outlier`, `quantized_classifier` | `ch36_quantization` | 모델의 크기 = 매개변수의 수 × 비트 수. float16은 2장을 이어받고, 양자화는 눈금 간격과 영점으로 설명. 오차의 크기가 간격 / √12임을 재서 확인. 큰 값 하나가 눈금을 다 가져가는 문제와 범위 자르기. 숫자 분류기를 8비트로 줄여도 정확도 98.0% 그대로, 4비트 96.0%, 3비트 90.6%. PyTorch의 `quantize_per_tensor`와 대조(`reference/ch36_expected.json`). 양자화 논문의 2.1절을 확인 |
| 부록 A, B, C, E | 2026-11-28 | (없음) | (없음) | A는 기호 사전과 그리스 문자 표(처음 나온 장으로 링크). B는 미분 공식표로, `examples/test_appendix.py`가 표의 모든 공식을 수치 미분과 대조. C는 각 장의 세 줄 요약을 mdBook의 `#include`로 불러옴(장마다 요약에 `ANCHOR: summary` 표시). E는 `docs/next_edition.md`를 독자에게 보이는 말로 옮김 |

## 저자가 확인할 것

급하지 않습니다. 틈날 때 보면 됩니다.

- **폰에서 확인.** 폰으로 실험실 페이지를 열어 실행 칸을 실행하고 주황색
  점을 손가락으로 끌어 봅니다. 걸린 시간을 아래 로딩 시간 표에 적습니다.
- **처음부터 끝까지 읽어 보기.** 1차 독자는 저자입니다. 읽다가 막히는
  곳, 설명이 건너뛴 곳, 틀린 것 같은 곳을 알려 주면 고칩니다. 숫자와
  공식은 테스트가 지키지만, 설명이 쉬운지는 읽어 봐야 압니다.
- **한국어 부제.** 지금은 "그림과 파이썬으로 익히는 딥러닝 수학"입니다.
  저자가 2026-11-29에 "딥러닝 수학"이라는 말이 맞는지 물었습니다. 책의
  37개 장 가운데 27개(1~4부)는 수학 자체이고, 딥러닝은 그 수학을 왜
  배우는지 알려 주는 길잡이입니다. 에이전트의 제안은 제목은 두고 부제만
  "그림과 파이썬으로 익히는, 딥러닝에 필요한 수학"으로 바꾸는 것입니다.
  저자의 결정을 기다립니다. 바꿀 곳은 `book/book.toml`, `book/src/cover.md`,
  `README.md`, `docs/proposal.md`입니다.
- **원고의 라이선스.** 아직 붙이지 않았습니다(AGENTS.md). 코드는 MIT입니다.
- **28장의 데이터를 받는 방법.** 데이터는 저장소에도 책 사이트에도 두지
  않았습니다. 테스트와 출력 생성은 `scripts/download_data.py`가 UCI의 원래
  위치에서 받고, 브라우저는 같은 파일(SHA-256이 같음)을 싣고 있는
  scikit-learn 저장소에서 jsDelivr로 받습니다. UCI가 다른 사이트의 페이지에서
  읽는 것을 허락하지 않기 때문입니다(CORS 헤더가 없음). 책 사이트에 파일을
  함께 올리면 더 빠르고 jsDelivr에 덜 기대지만, 그것은 데이터를 다시
  배포하는 일이라 저자의 결정으로 남겼습니다(CC BY 4.0이라 출처를 밝히면
  허용됩니다).
- **22장의 자동 미분 클래스 이름.** 라이브러리 이름은 붙이지 않고 클래스
  `Value` 하나로 두었습니다(임시 결정). 이름을 붙이고 싶으면 알려 주세요.

## 통독하며 고친 것 (2026-11-29)

에이전트가 0장부터 36장과 부록 A, B, C, E를 처음부터 끝까지 읽고 고쳤습니다.
부록 D는 0~10장의 풀이까지만 읽었고, 나머지는 테스트가 숫자를 지킨다는
데 기댔습니다. 찾은 문제는 대부분 "장 사이에서 말이 어긋나는 곳"이었습니다.

- **없는 말을 인용한 곳.** 29장과 32장이 24장에서 했다고 인용한 "독립인 것을
  더하면 분산이 더해진다"가 24장에 없었습니다. 24장에 설명을 더했습니다.
  36장이 인용한 "2장의 덧셈 순서" 이야기도 2장에 없어서 문장을 고쳤습니다.
- **숫자가 어긋난 곳.** 3장과 12장이 28장의 분류기를 입력 784개짜리로
  예고했는데 실제는 64개입니다. 28장은 0장의 숫자를 9개라고 했는데 8개입니다.
  13장은 7장의 내용을 9장의 것으로 적었습니다.
- **정의하기 전에 쓴 말.** "토큰"(24·26·27장, 정의는 32장)은 "단어"로
  바꿨습니다. "특성"(25장)과 "샘플"(29장)은 처음 나오는 자리에 뜻을
  적었습니다.
- **같은 것을 다르게 부른 곳.** 6부만 "낱말"이라고 써서 앞 장들의 "단어"로
  맞췄습니다. 28장의 "바퀴"는 20장의 "에포크"와 같은 말임을 밝혔습니다.
- **다른 장으로 가는 링크.** 앞쪽 장들은 뒤쪽 장이 쓰이기 전에 써서 링크가
  없었습니다. 장마다 다른 장을 처음 언급하는 자리 148곳에 링크를 걸었습니다.
  요약(ANCHOR) 안에는 걸지 않습니다. 부록 C가 그 부분을 다른 경로에서
  불러오기 때문입니다.
- **맺음말.** 1~3부에만 있던 "이것으로 N부가 끝났어요"를 4부와 5부에도
  넣었고, 36장 끝에 "책을 마치며"를 더했습니다.

장을 새로 쓸 때 같은 일이 생기지 않도록, 다른 장의 내용을 "~라고 했어요"로
인용할 때는 그 장을 열어 그 말이 정말 있는지 확인합니다.

## 장을 쓰며 정한 것

- 0장은 번호 없는 장으로 목차 맨 앞에 둡니다. mdBook이 번호를 1부터
  매기므로, 이렇게 해야 목차의 번호가 책의 장 번호와 맞습니다. 부록과
  실험실도 번호 없는 장입니다.
- 정적인 그림은 `scripts/figures/chNN.py`가 만듭니다. 공통 도우미는
  `scripts/figures/common.py`입니다.
- 테스트는 `run_chapter("ch00")` 픽스처로 그 장의 예제를 실행해 변수를
  들여다봅니다(`examples/conftest.py`).
- 커밋 전 확인은 `PYTHON=<가상 환경의 파이썬> sh scripts/check.sh`로 한 번에
  합니다.
- 글과 코드로 된 그림은 `figure.js`의 `createPanel`과 `htmlElement`로
  만들고, 스타일은 `interactive.css`에 그림 이름을 접두사로 붙여 둡니다.
- 실행 칸의 출력에 숫자 뒤 조사(을/를)를 붙이지 않습니다. 숫자에 따라
  틀린 문장이 됩니다.
- 게시 워크플로는 `book/`이나 `examples/`가 바뀐 푸시에서 저절로 돕니다
  (0장 푸시에서 확인).
- 실행 칸에서 경고(`RuntimeWarning`)가 나는 코드는 쓰지 않습니다. 저장된
  출력에는 표준 출력만 담기는데 브라우저에서는 경고도 보여서 둘이
  달라집니다.
- 원처럼 가로세로 비율이 맞아야 하는 그림은 `createPlane`에
  `equalScale: true`를 줍니다.
- 함수를 고르거나 범위를 바꾸는 그림은 `mount` 안에서 컨테이너를 비우고
  다시 그립니다(`ch06_activations`).
- 벡터는 `plane.addArrow`로 그립니다.
- **브라우저 확인에 키보드를 넣습니다.** mdBook은 화살표 키로 앞뒤 장을
  넘기는데, 7장을 쓰다가 그림의 점에서 화살표 키를 누르면 페이지가 넘어가
  버리는 것을 발견했습니다. `loader.js`가 실행 칸과 그림 안의 키 입력을
  문서로 올려 보내지 않게 막았습니다. 장을 확인할 때 점에 초점을 두고
  화살표 키를 눌러 값이 바뀌고 페이지가 그대로인지 봅니다.
- SVG 그림의 글자에 `<`나 `>`를 쓸 때는 `&lt;`, `&gt;`로 적습니다.
- `order.txt`의 순서는 본문에 실행 칸이 나오는 순서와 같게 둡니다.
- 역행렬이나 분해처럼 선형대수 라이브러리가 푸는 계산의 결과는 실행 칸에서
  그대로 찍지 않습니다. 맥, 리눅스, 브라우저가 서로 다른 구현을 써서 끝자리나
  `-0.`이 달라질 수 있습니다. 손으로 적은 값을 쓰거나 반올림해서 찍습니다.
- 변형한 격자를 그리는 정적인 그림은 `common.py`의 `transformed_panel`을 씁니다.
- 선택 목록이 필요한 그림은 `figure.js`의 `createSelect`를 씁니다.
- 글자를 입력받는 그림은 `figure.js`의 `createTextInput`을 씁니다.
- 슬라이더를 움직일 때 그림을 다시 그려야 하면, 그림을 담는 자리(`stage`)만
  비우고 슬라이더는 한 번만 만듭니다. 슬라이더까지 다시 만들면 끄는 도중에
  끊깁니다(`ch14_zoom`).
- 슬라이더 옆의 글자를 값 그대로가 아니라 다르게 보이려면 `createSlider`에
  `format`을 줍니다.
- 한 장의 예제는 이름 공간을 함께 쓰므로, 뒤 예제가 앞 예제의 변수 이름을 다른
  뜻으로 다시 쓰지 않게 합니다. 테스트가 앞 예제의 변수를 읽을 때 틀린 값을
  보게 됩니다(15장에서 겪음).
- 도우미로 그릴 수 없는 모양(다이얼 등)은 `figure.js`의 `svgElement`로 직접
  그립니다(`ch16_gears`).
- 입력이 둘인 함수는 등고선 지도로 그립니다. 움직이는 그림은
  `plane.addContours`, 정적인 그림은 `common.py`의 `contour_map`입니다. 두
  도우미는 같은 색과 같은 방법을 씁니다. 지도를 먼저 그리고 축을 그 위에
  그립니다.
- 눈금 숫자에는 흰 테두리를 둘러, 색칠된 지도 위에서도 읽히게 했습니다(18장에서
  모든 그림에 적용).
- 여러 그림이 함께 쓰는 자료는 `figures/` 아래에 따로 모듈로 두고
  가져옵니다(`ch18_surfaces.js`).
- 파이썬에서 `x ** 2`는 넘치면 `OverflowError`를 내지만 `x * x`는 `inf`를
  돌려줍니다. 넘치는 것을 보이는 예제에서는 곱셈으로 씁니다.
- 방법이나 설정을 비교하는 예제는 숫자를 먼저 실험해서, 한쪽에만 유리하지 않은
  설정을 고르고 본문에 그 설정을 밝힙니다.
- 그림에서 무작위가 필요하면 씨앗이 고정된 난수 생성기를 그림 안에 둡니다
  (`ch20_minibatch`의 `createRandom`).
- `mdbook serve`가 떠 있는 동안 `mdbook build`를 따로 돌리면, 두 빌드가 겹쳐서
  결과 파일이 잠깐 없을 수 있습니다. 다시 실행하면 됩니다.
- 신경망과 계산 그래프 같은 그림은 `figure.js`의 `createDiagram`으로
  그립니다.
  노드의 `setNote`로 값 아래에 그래디언트를 적고 `setHighlighted`로 지금
  계산하는 노드를 강조합니다(22장).
- PyTorch와 대조할 값은 `reference/chNN_*.py`가 만들어 `reference/`에 JSON으로
  저장하고, 테스트는 그 파일만 읽습니다. 그래서 테스트 환경에는 PyTorch가
  필요 없습니다. 참조용 가상 환경은 따로 둡니다(`reference/requirements.txt`).
- 연습 문제의 풀이는 추측으로 적지 않고 실제로 돌려 본 결과에 맞춥니다.
  22장 연습 4(그래디언트를 지우지 않으면)는 "발산한다"가 아니라 "오르내리며
  덜 줄어든다"가 사실이었습니다.
- 그림의 글에도 숫자나 이름 뒤에 조사(을/를, 은/는)를 붙이지 않습니다.
- 예제 파일 이름을 `test_`로 시작하거나 `_test`로 끝내지 않습니다. pytest가
  테스트로 알고 따로 실행하려다 실패합니다(23장에서 겪음).
- 분수로 딱 떨어지는 확률은 표준 라이브러리의 `fractions.Fraction`으로
  보입니다.
- 그래프를 그리는 예제는 앞 예제가 이미 가져왔더라도 `import matplotlib.pyplot
  as plt`를 스스로 적습니다. 출력 생성기가 소스에 "matplotlib"이 있는지 보고
  그림을 저장하기 때문입니다. `examples/test_conventions.py`가 이것과
  `order.txt`에 빠진 예제가 없는지를 확인합니다.
- 막대그래프처럼 세로축이 막대를 가르면 안 되는 정적인 그림은 `plane.axes`
  대신 바닥 선만 그립니다(`scripts/figures/ch24.py`의 `baseline`).
- `figure.js`의 `COLORS`에 `red`를 더했습니다(정적인 그림의 `RED`와 같은 색).
- 값을 한 줄에 늘어놓는 그림은 `createPlane`에 `numberLine: true`를 줍니다.
  세로축과 가로 격자를 그리지 않습니다(`ch25_outlier`).
- 책의 분산과 표준편차는 따로 말하지 않으면 N으로 나눕니다(NumPy의 기본값).
- 정적인 그림에서 로그처럼 한쪽 끝에서 값이 끝없이 커지는 곡선은 `plane.curve`
  대신 범위를 정해 `polyline`으로 그립니다. `curve`는 NaN을 건너뛰지 못합니다.
- 예제가 읽는 데이터 파일은 `data/<이름>`으로 적습니다. 저장소 루트에서
  실행한다고 봅니다. 브라우저에서는 `python_worker.js`가 코드에서 그 경로를
  찾아, 실행하기 전에 `data_files.js`에 적힌 위치에서 받아 파이썬이 볼 수
  있는 자리에 둡니다.
- 큰 그림의 계산은 따로 모듈로 떼어 순수한 함수로 둡니다(`ch28_network.js`).
  파이썬 테스트가 같은 입력의 값을 고정해 두고, 브라우저에서 그 모듈을
  불러 같은 값이 나오는지 대조합니다.
- 격자에 그리는 그림은 초점을 받는 요소 하나에 커서를 두고 방향키,
  스페이스, 백스페이스로 조작하게 합니다(`ch28_digits`).
- 행렬곱이 든 학습 반복문의 출력도 맥, 리눅스, 브라우저에서 같았습니다.
  작은 차이가 커지는지는 가중치를 1e-15만큼 흔들어 보고 판단했습니다
  (28장: 손실의 차이가 1e-15 수준에 머묾).
- `examples/test_conventions.py`가 `order.txt`의 순서와 본문에 실행 칸이 나오는
  순서가 같은지도 확인합니다(29장에서 어긋난 것을 브라우저 확인에서 발견).
- 정적인 그림의 아래 첨자는 유니코드 첨자 글자 대신 `tspan`을 내려 씁니다.
  글꼴에 없는 글자(ₙ 등)가 네모로 나옵니다(`scripts/figures/ch29.py`의 `term`).
- 논문을 인용할 때는 arXiv나 학회 페이지의 서지 정보를 받아 제목, 저자, 연도를
  확인하고, 본문이 기대는 식은 논문 안에서 찾아 식 번호를 각주에 적습니다.
- 미리보기 서버(`mdbook serve`)가 떠 있을 때는 `mdbook build`를 따로 돌린
  직후에 페이지를 열지 않습니다. 두 빌드가 겹쳐 그림 모듈이 404가 됩니다.
  서버가 스스로 다시 빌드하기를 2초쯤 기다리거나, 다시 엽니다.
- 그림에서 최소제곱 문제를 풀 때는 하우스홀더 변환을 씁니다
  (`ch30_strength.js`의 `leastSquares`). 9차 다항식처럼 조건이 나쁜 문제에서
  정규방정식은 자릿수를 잃습니다.
- **아슬아슬한 설정의 숫자는 싣지 않습니다.** 학습률이 한계에 가까운 학습은
  처음 가중치를 1e-15만큼 흔들어도 결과가 크게 달라져서, 맥·리눅스·브라우저가
  서로 다른 숫자를 냅니다(31장: 상수 학습률 0.1에서 마지막 손실이 0.09~0.28).
  실행 칸에 넣을 설정은 먼저 그렇게 흔들어 보고, 결과가 그대로인 것만 고릅니다.
  신경망이 죽어서 손실이 정확히 log 10이 되는 경우는 흔들어도 그대로입니다.
- 값이 같은 것이 있는 배열을 정렬해 찍을 때는 `np.argsort(..., kind="stable")`을
  씁니다. 기본 정렬은 동률의 순서가 기계에 따라 달라질 수 있습니다(34장).
- 그림의 안내 문구("이렇게 해 보면 이렇게 된다")도 실제로 해 보고 적습니다.
  34장에서 "온도가 높을 때 top-p로 꼬리가 잘린다"고 썼다가, 해 보니 13개나
  남아서 고쳤습니다. 그런 숫자는 테스트에도 넣습니다.
- 그림에 픽셀 이미지를 그릴 때는 `canvas`를 씁니다(`ch35_low_rank`의 `paint`).
  `image-rendering: pixelated`로 키우고, `role="img"`와 `aria-label`을 답니다.
- 특잇값 분해의 결과를 실행 칸에서 찍을 때는 특잇값, 조각의 곱, 기울기의 비처럼
  특이벡터의 부호가 뒤집혀도 같은 값만 찍습니다.
- **동점이 생기는 계산의 결과는 찍지 않습니다.** 36장에서 2비트로 양자화한
  분류기의 정확도가 맥에서 0.330, 브라우저에서 0.333으로 달랐습니다. 가중치가
  세 가지 값뿐이라 점수가 똑같은 클래스가 생기고, `argmax`가 그 동점을 어떻게
  가르느냐가 덧셈 순서에 달려 있었습니다. 1등과 2등의 차이가 넉넉한지 재 보고
  (36장의 테스트), 아슬아슬하면 다른 값을 찍습니다.
- 자바스크립트의 `Math.round`는 .5를 위로 올리고 NumPy의 `np.round`는 짝수
  쪽으로 보냅니다. 그림이 예제와 같은 값을 내야 하면 맞춰 줍니다
  (`ch36_quantization.js`의 `roundTrip`).
- 장의 "세 줄 요약"은 `<!-- ANCHOR: summary -->`와 `<!-- ANCHOR_END: summary -->`
  사이에 둡니다. 부록 C가 그 사이를 불러옵니다. `examples/test_conventions.py`가
  모든 장에 표시가 있고 부록이 모든 장을 불러오는지 확인합니다.

## 뼈대에서 정한 것 (2026-11-28)

| 항목 | 결정 | 근거 |
|---|---|---|
| 수식 | `mdbook-katex` 0.9.4 | 빌드할 때 미리 그림. mdBook 0.4.48과 짝이 맞는 마지막 버전(0.10은 mdBook 0.5용). 미리 빌드된 바이너리가 없어 CI에서 `cargo install`하고 캐시함 |
| 브라우저 파이썬 | Pyodide 314.0.8 (파이썬 3.14.2, NumPy 2.4.6, matplotlib 3.10.8) | 2026-11-28 기준 최신 릴리스. jsDelivr에서 불러옴 |
| 테스트 환경 | 파이썬 3.14, 같은 NumPy와 matplotlib | 브라우저와 같은 코드로 계산하게 함 |
| 저장된 출력의 검사 | 글자는 바이트까지, 그림은 있는지만 | SVG의 바이트는 플랫폼의 글꼴에 따라 달라질 수 있음 |
| 실행 칸의 편집기 | 꾸밈없는 `textarea` | 빌드 단계 없이 동작. 고치는 동안 문법 강조가 없는 것이 불편하면 그때 바꿈 |
| 자바스크립트 위치 | `book/src/interactive/` | mdBook은 `src` 안의 파일만 사이트로 복사함 |

## 로딩 시간

실행 버튼을 누른 때부터 결과가 나올 때까지입니다. 2026-11-28에 게시된
실험실 페이지를 저자의 맥(Chrome)에서 한 번씩 쟀습니다. 탭이 뒤에 있는
상태로 쟀고 반복하지 않았으므로 어림값입니다.

| 조건 | 첫 칸 (파이썬 + NumPy) | 둘째 칸 (matplotlib을 처음 씀) |
|---|---|---|
| 게시본, 처음 방문 | 8.3초 | 6.9초 |
| 게시본, 다시 방문 | 5.2초 | 6.1초 |
| 게시본, 폰 | (저자가 잼) | (저자가 잼) |

내려받는 크기(압축된 전송 크기, jsDelivr의 응답 헤더로 확인):

| 묶음 | 크기 |
|---|---|
| Pyodide 본체와 파이썬 표준 라이브러리 | 6.2MB |
| NumPy | 2.9MB |
| matplotlib과 그것이 끌고 오는 패키지 11개 | 9.9MB |

읽을 것:

- 첫 칸은 9MB쯤 받고, 그래프를 그리는 칸을 처음 실행하면 10MB를 더
  받습니다. 다시 방문해도 5~6초가 걸리는 것은 내려받기가 아니라 파이썬을
  띄우고 패키지를 푸는 시간입니다.
- matplotlib은 다시 방문해도 6초가 걸립니다. 계획이 정한 기준(처음 방문에
  10초)은 넘지 않았지만 폰에서는 더 걸릴 것입니다. 폰에서 재 보고 길면,
  실행 칸의 그래프를 matplotlib 대신 `figure.js`로 그리는 방안을 저자와
  의논합니다(계획 Task 9의 Step 5).
- 한 페이지 안에서는 처음 한 번만 기다립니다. 그 뒤의 실행은 바로
  끝납니다.

## 알려진 한계

- 실행 칸의 그래프에는 한글을 쓸 수 없습니다(브라우저의 matplotlib에 한글
  글꼴이 없음).
- 실행 칸을 "중지"하면 그 페이지의 파이썬 변수가 모두 지워지고, 다음
  실행은 파이썬을 다시 불러옵니다(브라우저 캐시에서 읽으므로 내려받지는
  않음).
- 자동화된 브라우저 테스트는 없습니다. 실행 칸과 움직이는 그림은 사람이
  (또는 에이전트가 브라우저 도구로) 실험실 페이지에서 확인합니다.
