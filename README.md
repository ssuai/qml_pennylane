# PennyLane 예제 노트북: *Machine Learning with Quantum Computers*

[한국어](#pennylane-예제-노트북-machine-learning-with-quantum-computers) · [English](#english)

교재 *Machine Learning with Quantum Computers*(Maria Schuld, Francesco Petruccione, Springer 2021)의 **Example N.M**마다 하나씩 만든 [PennyLane](https://pennylane.ai/) 실습 노트북입니다. 교재가 있어야 내용을 따라갈 수 있습니다.
같은 노트북의 CUDA-Q 판은 [ssuai/qml_cudaq](https://github.com/ssuai/qml_cudaq)에 있습니다. 내용은 같고 회로를 만드는 코드만 다릅니다. 계산 결과도 같지만, 샘플링한 값은 난수에 따라 조금씩 다르고, 예제 2.1은 픽셀을 교재의 큐비트 순서로 넣어서 학습 결과(손실, 정확도)가 다릅니다.

## 1. 빠른 시작

**Google Colab:** 아래 표의 *Open in Colab* 버튼을 누르고 위에서부터 차례로(Run All) 실행하세요. 첫 코드 셀이 PennyLane이 없으면 설치합니다(30초쯤).

**내 컴퓨터:**

```bash
git clone https://github.com/ssuai/qml_pennylane.git && cd qml_pennylane
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt jupyterlab
jupyter lab ex3-9_grover_search.ipynb
```

- **시뮬레이터:** 모든 노트북이 PennyLane의 상태 벡터 시뮬레이터 `default.qubit`을 씁니다. 설정 셀은 PennyLane 버전을 `pennylane 0.45.1`처럼 출력합니다.
- **실행 방법:** 노트북에는 한 번 실행한 출력(그림 포함)이 저장되어 있어서, GitHub에서 바로 결과를 볼 수 있습니다. 직접 실행할 때는 위에서부터 차례로(Run All) 실행하세요.
- **실행 시간:** 노트북 하나가 노트북 PC의 CPU에서 대략 2분 안에 끝나도록 만들었습니다.

## 2. 노트북 목록

파일 이름은 `ex<장>-<예제 번호>_<핵심어>.ipynb` 형식입니다. 예제 3.10은 `ex3-10_matrix_inversion.ipynb`입니다.
1, 6, 8, 9장에는 번호 붙은 예제가 없어서 노트북도 없습니다. 교재 그림은 `figures/`에 있습니다.

| 예제 | 노트북 | 내용 | Colab |
|---|---|---|---|
| 2.1 | [`ex2-1_image_recognition`](ex2-1_image_recognition.ipynb) | 이미지 인식 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-1_image_recognition.ipynb) |
| 2.2 | [`ex2-2_time_series`](ex2-2_time_series.ipynb) | 시계열 예측 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-2_time_series.ipynb) |
| 2.3 | [`ex2-3_hypothesis_guessing`](ex2-3_hypothesis_guessing.ipynb) | 가설 추측 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-3_hypothesis_guessing.ipynb) |
| 2.4 | [`ex2-4_board_games`](ex2-4_board_games.ipynb) | 보드게임 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-4_board_games.ipynb) |
| 2.5 | [`ex2-5_xor_function`](ex2-5_xor_function.ipynb) | XOR 함수 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-5_xor_function.ipynb) |
| 2.6 | [`ex2-6_concentric_circles`](ex2-6_concentric_circles.ipynb) | 동심원 데이터 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-6_concentric_circles.ipynb) |
| 3.1 | [`ex3-1_particle_box`](ex3-1_particle_box.ipynb) | 상자 속 입자 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-1_particle_box.ipynb) |
| 3.2 | [`ex3-2_weather_markov`](ex3-2_weather_markov.ipynb) | 날씨의 확률적 기술 (마르코프 연쇄) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-2_weather_markov.ipynb) |
| 3.3 | [`ex3-3_entangling_circuit`](ex3-3_entangling_circuit.ipynb) | 얽힘 회로 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-3_entangling_circuit.ipynb) |
| 3.4 | [`ex3-4_binary_representation`](ex3-4_binary_representation.ipynb) | 기저 인코딩 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-4_binary_representation.ipynb) |
| 3.5 | [`ex3-5_amplitude_encoding`](ex3-5_amplitude_encoding.ipynb) | 진폭 인코딩 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-5_amplitude_encoding.ipynb) |
| 3.6 | [`ex3-6_time_evolution`](ex3-6_time_evolution.ipynb) | 시간 진화 인코딩 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-6_time_evolution.ipynb) |
| 3.7 | [`ex3-7_hamiltonian_encoding`](ex3-7_hamiltonian_encoding.ipynb) | 해밀토니안 인코딩 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-7_hamiltonian_encoding.ipynb) |
| 3.8 | [`ex3-8_intractable_search`](ex3-8_intractable_search.ipynb) | 다루기 어려운 문제: 금고 열기 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-8_intractable_search.ipynb) |
| 3.9 | [`ex3-9_grover_search`](ex3-9_grover_search.ipynb) | 2큐비트 그로버 탐색 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-9_grover_search.ipynb) |
| 3.10 | [`ex3-10_matrix_inversion`](ex3-10_matrix_inversion.ipynb) | 양자 역행렬 루틴(HHL) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-10_matrix_inversion.ipynb) |
| 3.11 | [`ex3-11_energy_estimation`](ex3-11_energy_estimation.ipynb) | 에너지 기댓값 추정 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-11_energy_estimation.ipynb) |
| 3.12 | [`ex3-12_qaoa_hamiltonian`](ex3-12_qaoa_hamiltonian.ipynb) | QAOA 비용 해밀토니안 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-12_qaoa_hamiltonian.ipynb) |
| 4.1 | [`ex4-1_state_preparation`](ex4-1_state_preparation.ipynb) | 상태 준비 (Möttönen 등) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex4-1_state_preparation.ipynb) |
| 5.1 | [`ex5-1_quine_mccluskey`](ex5-1_quine_mccluskey.ipynb) | Quine–McCluskey 불 함수 압축 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-1_quine_mccluskey.ipynb) |
| 5.2 | [`ex5-2_single_qubit_gate`](ex5-2_single_qubit_gate.ipynb) | 신경망 층으로서의 단일 큐비트 게이트 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-2_single_qubit_gate.ipynb) |
| 5.3 | [`ex5-3_controlled_gate`](ex5-3_controlled_gate.ipynb) | 신경망 층으로서의 제어 게이트 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-3_controlled_gate.ipynb) |
| 7.1 | [`ex7-1_grover_sparse_superposition`](ex7-1_grover_sparse_superposition.ipynb) | 희소 데이터 중첩에서의 그로버 탐색 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-1_grover_sparse_superposition.ipynb) |
| 7.2 | [`ex7-2_ventura_martinez`](ex7-2_ventura_martinez.ipynb) | Ventura–Martinez 그로버 탐색 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-2_ventura_martinez.ipynb) |
| 7.3 | [`ex7-3_bayesian_net`](ex7-3_bayesian_net.ipynb) | 베이지안 망 양자 모델 준비 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-3_bayesian_net.ipynb) |

## 3. 노트북 구성

노트북 본문은 영어로 작성했고, 대체로 아래 순서를 따릅니다.

1. **제목과 학습 목표:** 예제가 교재의 어느 절에 속하는지, 무엇을 보게 되는지 소개합니다.
2. **설정:** 패키지를 불러오고, PennyLane 버전을 출력하고, 시뮬레이터 `device(n_wires)`를 정의하고, 난수 시드를 고정합니다.
3. **교재 설정과 핵심 수식:** 예제의 설정을 풀어 쓰고 사용할 수식을 정리합니다.
4. **numpy 기준 계산:** 교재의 수치를 numpy로 재현합니다.
5. **PennyLane 구현:** 게이트를 차례로 거는 Python 함수로 회로를 만들고, `@qml.qnode`로 결과를 얻습니다. 상태는 `qml.state()`, 측정 결과는 `qml.counts()`(샷 수는 `qml.set_shots`), 기댓값은 `qml.expval()`로 얻고, 회로는 `qml.draw`로 그립니다.
6. **검증:** `assert`로 PennyLane 결과가 교재와 numpy 계산에 맞는지 확인합니다.
7. **시각화:** 노트북마다 그림이 3개 이상 있습니다. 예를 들면 다음과 같습니다.
   - 연산 전후의 진폭·확률 막대그래프
   - 블로흐 구
   - 행렬 히트맵
   - 파라미터 스윕
   - 결정 경계
   - 샘플링 히스토그램
8. **Explore:** 파라미터, 샷 수, 입력을 바꿔 볼 수 있는 셀입니다.
9. **Key takeaways:** 핵심 정리입니다.

**교재 예제가 개념적이거나 순수 고전적인 경우:** 이미지 인식, 보드게임, 금고 열기, Quine–McCluskey가 여기에 해당합니다. 이런 노트북은 먼저 고전적인 아이디어를 numpy로 보여 줍니다. 이어서 교재의 양자 방법과 이어지는 작은 PennyLane 예시를 덧붙이고, 그 부분이 교재 내용을 넘어선다는 점을 Markdown으로 밝혀 두었습니다.

**교재 오류:** 노트북은 강의 자료 저장소의 `chapters/ERRATA.md`에 정리한 수정값을 따릅니다. 인쇄본 값과 다른 곳에는 짧은 메모를 달았습니다.

## 4. 큐비트 순서

PennyLane의 순서는 교재와 같습니다. 와이어 0이 맨 왼쪽 비트(최상위 비트)입니다. `qml.state()`, `qml.probs()`, `qml.counts()`의 비트열, `qml.matrix(..., wire_order=range(n))` 모두 그렇습니다.

설정 셀의 `device(n_wires)`는 와이어를 `0 … n_wires-1`로 고정한 시뮬레이터를 만듭니다. 와이어를 정하지 않은 디바이스에서는 PennyLane이 회로에서 처음 쓰인 순서대로 와이어를 정렬하고 쓰지 않은 와이어는 빼 버려서, 상태 벡터의 순서가 교재와 달라질 수 있습니다. 노트북을 고치거나 새로 만들 때도 항상 `device(n)`을 쓰세요.

## 5. CUDA-Q 판과 다른 점, 알려진 문제

- **예제 2.1 (이미지 인식) — 학습 결과가 다름:** 이 판은 픽셀을 교재의 큐비트 순서(큐비트 0 = 최상위 비트)로 넣고, CUDA-Q 판은 큐비트 0이 최하위 비트인 순서로 넣습니다. 분류기가 서로 다른 모델이 되어 학습 결과가 다릅니다.

  | 항목 | CUDA-Q 판 | PennyLane 판 |
  |---|---|---|
  | 최종 학습 손실 | 0.392 | 0.236 |
  | 테스트 정확도 | 1.000 | 0.967 |

  CUDA-Q 판의 순서로 넣어도 최적화(COBYLA)가 작은 반올림 차이로 다른 길을 가서(손실 0.378) 같은 숫자가 나오지 않으므로, 교재 순서를 택했습니다. 본문에는 이 숫자를 인용한 곳이 없습니다.
- **예제 3.12 그림 4 — 전역 위상 기준:** CUDA-Q 판은 "가장 큰 진폭"을 위상 기준으로 삼는데, 이 상태는 네 진폭의 크기가 모두 같아서 어느 것이 기준이 될지가 반올림 오차로 정해집니다. 이 판은 기준을 진폭의 합(`ref = psi.sum()`)으로 바꿔 원래 그림과 설명이 그대로 나오게 했습니다. CUDA-Q 판은 아직 고치지 않았습니다(지금은 우연히 맞게 나옴).
- **예제 2.4 회로 그림:** 판의 비트를 여러 판에 한꺼번에 계산(parameter broadcasting)하려고 `qml.X` 대신 `qml.RX(π·bit)`로 넣어서, 회로 그림에 `RX(3.142)`가 보입니다. 전역 위상만 다르고 확률은 같습니다.
- **측정 결과 표시:** 예제 2.3, 3.4, 3.8, 3.11, 5.1은 레지스터가 크거나 나오지 않는 결과가 많아 `qml.counts()`가 실제로 나온 비트열만 보여 줍니다(나머지 예제는 `all_outcomes=True`로 0회인 결과도 보여 줌).
- **샘플링 값:** 난수가 달라 CUDA-Q 판과 조금씩 다릅니다(예: 예제 7.3에서 증폭 후 추정한 p(G=1|e)가 0.786, CUDA-Q 판은 0.812). 모두 통계 오차 안이고 `assert`도 통과합니다.

## 6. 테스트

```bash
pip install -r requirements-dev.txt
python -m pytest                             # 전체
python -m pytest -m "not execute"            # 정적 검사만 (몇 초)
```

노트북을 고친 뒤에는 `python tools/execute_notebooks.py`로 다시 실행해 저장된 출력을 갱신하세요.

`tests/test_notebooks.py`가 하는 일은 다음과 같습니다. GitHub Actions도 푸시할 때마다 같은 테스트를 실행합니다.
- 모든 교재 예제에 노트북이 하나씩 있는지 확인합니다.
- 파일 이름, 제목, Colab 버튼, 설치 셀과 설정 셀, PennyLane 사용, 그림 링크, 저장된 출력이 오류 없는 한 번의 실행에서 나왔는지, 그림 수와 Key takeaways가 있는지 확인합니다.
- 노트북을 처음부터 끝까지 실행해 봅니다.

## 7. 라이선스

노트북과 테스트 코드는 [MIT 라이선스](LICENSE)를 따릅니다. `figures/`의 그림은 교재 *Machine Learning with Quantum Computers*(Springer)의 그림이나 그것을 다시 그린 것으로, MIT 라이선스에 포함되지 않습니다.

---

<a id="english"></a>

# PennyLane example notebooks: *Machine Learning with Quantum Computers*

[PennyLane](https://pennylane.ai/) notebooks, one for each **Example N.M** in the textbook *Machine Learning with Quantum Computers* (Maria Schuld and Francesco Petruccione, Springer 2021). You need the book to follow them.
The CUDA-Q edition of the same notebooks is at [ssuai/qml_cudaq](https://github.com/ssuai/qml_cudaq). The content is the same; only the code that builds the circuits differs. Computed results are the same too, except that sampled values vary with the random numbers and that Example 2.1 encodes the pixels in the book's qubit order, so its training results (loss, accuracy) differ.

## 1. Quick start

**Google Colab:** click the *Open in Colab* button in the table below and run the notebook top to bottom (Run All). The first code cell installs PennyLane if it is missing (about 30 seconds).

**Your own computer:**

```bash
git clone https://github.com/ssuai/qml_pennylane.git && cd qml_pennylane
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt jupyterlab
jupyter lab ex3-9_grover_search.ipynb
```

- **Simulator:** all notebooks use PennyLane's state-vector simulator `default.qubit`. The setup cell prints the PennyLane version, for example `pennylane 0.45.1`.
- **How to run:** the notebooks are stored with the outputs (figures included) of one run, so you can read the results on GitHub. When you run them yourself, run them top to bottom (Run All).
- **Run time:** each notebook is designed to finish in about 2 minutes on a laptop CPU.

## 2. Notebooks

File names follow `ex<chapter>-<example>_<keyword>.ipynb`; for example, Example 3.10 is `ex3-10_matrix_inversion.ipynb`.
Chapters 1, 6, 8 and 9 have no numbered examples, so they have no notebooks. The book figures the notebooks show are in `figures/`.

| Example | Notebook | Topic | Colab |
|---|---|---|---|
| 2.1 | [`ex2-1_image_recognition`](ex2-1_image_recognition.ipynb) | Image recognition | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-1_image_recognition.ipynb) |
| 2.2 | [`ex2-2_time_series`](ex2-2_time_series.ipynb) | Time series forecasting | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-2_time_series.ipynb) |
| 2.3 | [`ex2-3_hypothesis_guessing`](ex2-3_hypothesis_guessing.ipynb) | Hypothesis guessing | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-3_hypothesis_guessing.ipynb) |
| 2.4 | [`ex2-4_board_games`](ex2-4_board_games.ipynb) | Board games | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-4_board_games.ipynb) |
| 2.5 | [`ex2-5_xor_function`](ex2-5_xor_function.ipynb) | The XOR function | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-5_xor_function.ipynb) |
| 2.6 | [`ex2-6_concentric_circles`](ex2-6_concentric_circles.ipynb) | Concentric circles | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex2-6_concentric_circles.ipynb) |
| 3.1 | [`ex3-1_particle_box`](ex3-1_particle_box.ipynb) | Particle in a box | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-1_particle_box.ipynb) |
| 3.2 | [`ex3-2_weather_markov`](ex3-2_weather_markov.ipynb) | Stochastic description of the weather (Markov chain) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-2_weather_markov.ipynb) |
| 3.3 | [`ex3-3_entangling_circuit`](ex3-3_entangling_circuit.ipynb) | Entangling circuit | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-3_entangling_circuit.ipynb) |
| 3.4 | [`ex3-4_binary_representation`](ex3-4_binary_representation.ipynb) | Basis encoding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-4_binary_representation.ipynb) |
| 3.5 | [`ex3-5_amplitude_encoding`](ex3-5_amplitude_encoding.ipynb) | Amplitude encoding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-5_amplitude_encoding.ipynb) |
| 3.6 | [`ex3-6_time_evolution`](ex3-6_time_evolution.ipynb) | Time-evolution encoding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-6_time_evolution.ipynb) |
| 3.7 | [`ex3-7_hamiltonian_encoding`](ex3-7_hamiltonian_encoding.ipynb) | Hamiltonian encoding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-7_hamiltonian_encoding.ipynb) |
| 3.8 | [`ex3-8_intractable_search`](ex3-8_intractable_search.ipynb) | An intractable problem: cracking a safe | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-8_intractable_search.ipynb) |
| 3.9 | [`ex3-9_grover_search`](ex3-9_grover_search.ipynb) | Grover search on two qubits | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-9_grover_search.ipynb) |
| 3.10 | [`ex3-10_matrix_inversion`](ex3-10_matrix_inversion.ipynb) | Quantum matrix inversion (HHL) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-10_matrix_inversion.ipynb) |
| 3.11 | [`ex3-11_energy_estimation`](ex3-11_energy_estimation.ipynb) | Estimating an energy expectation | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-11_energy_estimation.ipynb) |
| 3.12 | [`ex3-12_qaoa_hamiltonian`](ex3-12_qaoa_hamiltonian.ipynb) | The QAOA cost Hamiltonian | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex3-12_qaoa_hamiltonian.ipynb) |
| 4.1 | [`ex4-1_state_preparation`](ex4-1_state_preparation.ipynb) | State preparation (Möttönen et al.) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex4-1_state_preparation.ipynb) |
| 5.1 | [`ex5-1_quine_mccluskey`](ex5-1_quine_mccluskey.ipynb) | Quine–McCluskey Boolean compression | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-1_quine_mccluskey.ipynb) |
| 5.2 | [`ex5-2_single_qubit_gate`](ex5-2_single_qubit_gate.ipynb) | A single-qubit gate as a neural-network layer | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-2_single_qubit_gate.ipynb) |
| 5.3 | [`ex5-3_controlled_gate`](ex5-3_controlled_gate.ipynb) | A controlled gate as a neural-network layer | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex5-3_controlled_gate.ipynb) |
| 7.1 | [`ex7-1_grover_sparse_superposition`](ex7-1_grover_sparse_superposition.ipynb) | Grover search on a sparse data superposition | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-1_grover_sparse_superposition.ipynb) |
| 7.2 | [`ex7-2_ventura_martinez`](ex7-2_ventura_martinez.ipynb) | Ventura–Martinez Grover search | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-2_ventura_martinez.ipynb) |
| 7.3 | [`ex7-3_bayesian_net`](ex7-3_bayesian_net.ipynb) | Preparing a Bayesian-net quantum model | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ssuai/qml_pennylane/blob/main/ex7-3_bayesian_net.ipynb) |

## 3. Notebook layout

The notebooks are written in English and mostly follow this order:

1. **Title and learning goals:** which section of the book the example belongs to and what you will see.
2. **Setup:** imports, the PennyLane version, the simulator factory `device(n_wires)`, and fixed random seeds.
3. **The book's setup and key equations:** the example in plain words and the equations it uses.
4. **numpy reference:** reproduces the book's numbers with numpy.
5. **PennyLane implementation:** a circuit is a Python function that applies gates; results come from `@qml.qnode`s: states from `qml.state()`, measurement counts from `qml.counts()` (shots set with `qml.set_shots`), expectation values from `qml.expval()`. `qml.draw` draws the circuit.
6. **Checks:** `assert`s that the PennyLane results match the book and the numpy reference.
7. **Visualisations:** each notebook has at least three figures, for example:
   - amplitude and probability bar charts before and after an operation
   - Bloch spheres
   - matrix heatmaps
   - parameter sweeps
   - decision boundaries
   - sampling histograms
8. **Explore:** cells for changing parameters, shot counts and inputs.
9. **Key takeaways:** a short summary.

**Conceptual or purely classical examples:** this covers image recognition, board games, cracking a safe and Quine–McCluskey. These notebooks first show the classical idea with numpy. They then add a small PennyLane example that connects to the book's quantum methods, and say in Markdown that this part goes beyond the book.

**Book errata:** the notebooks use the corrected values listed in `chapters/ERRATA.md` of the course-material repository. Where they differ from the printed book, a short note says so.

## 4. Qubit order

PennyLane uses the book's order: wire 0 is the left-most (most significant) bit. This holds for `qml.state()`, `qml.probs()`, the bit strings of `qml.counts()` and `qml.matrix(..., wire_order=range(n))`.

The setup cell's `device(n_wires)` makes a simulator with the wires fixed to `0 … n_wires-1`. On a device without fixed wires, PennyLane orders the wires by their first use in the circuit and drops unused ones, so a state vector can come out in a different order from the book. Always use `device(n)` when you change a notebook or write a new one.

## 5. Differences from the CUDA-Q edition, known issues

- **Example 2.1 (image recognition): different training results.** This edition encodes the pixels in the book's qubit order (qubit 0 = most significant bit); the CUDA-Q edition uses qubit 0 as the least significant bit. The classifiers are different models, so the training results differ.

  | Quantity | CUDA-Q edition | PennyLane edition |
  |---|---|---|
  | Final training loss | 0.392 | 0.236 |
  | Test accuracy | 1.000 | 0.967 |

  Using the CUDA-Q order does not give the same numbers either (the COBYLA optimiser takes another path after tiny rounding differences; loss 0.378), so this edition keeps the book's order. The text does not quote these numbers.
- **Example 3.12, Fig. 4: global-phase reference.** The CUDA-Q edition takes the largest amplitude as the phase reference, but all four amplitudes of this state have the same magnitude, so rounding errors decide which one is used. This edition uses the sum of the amplitudes (`ref = psi.sum()`), which reproduces the original figure and text. The CUDA-Q edition is not fixed yet (it currently comes out right by chance).
- **Example 2.4 circuit drawing:** to evaluate many boards at once (parameter broadcasting), the board bits are applied as `qml.RX(π·bit)` instead of `qml.X`, so the drawing shows `RX(3.142)`. This differs only by a global phase; the probabilities are the same.
- **Displayed counts:** Examples 2.3, 3.4, 3.8, 3.11 and 5.1 have large registers or many outcomes that never occur, so `qml.counts()` lists only the bit strings that were observed (the others use `all_outcomes=True` and also list outcomes with zero counts).
- **Sampled values** differ slightly from the CUDA-Q edition because the random numbers differ (e.g. the amplified estimate of p(G=1|e) in Example 7.3 is 0.786 here and 0.812 in the CUDA-Q edition). All stay within shot noise and every `assert` holds.

## 6. Tests

```bash
pip install -r requirements-dev.txt
python -m pytest                             # everything
python -m pytest -m "not execute"            # static checks only (seconds)
```

After changing a notebook, refresh its stored outputs with `python tools/execute_notebooks.py`.

What `tests/test_notebooks.py` does (GitHub Actions runs the same tests for every push):
- Every book example has exactly one notebook.
- File name, title, Colab badge, the install and setup cells, use of PennyLane, figure links, stored outputs that come from one run without errors, the number of figures and a Key takeaways section.
- Each notebook runs top to bottom.

## 7. License

The notebooks and the test code are under the [MIT License](LICENSE). The images in `figures/` are figures from the book *Machine Learning with Quantum Computers* (Springer) or redrawings of them, and are not covered by the MIT License.
