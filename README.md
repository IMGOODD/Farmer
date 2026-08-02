# Farmer - Day 2

`The Farmer Was Replaced`에서 호박, 풀, 나무, 당근을 6x6 구역 단위로 재배하는 코드입니다.

2일차에는 다음 기능을 구현했습니다.

- 밭 크기에 맞춘 최대 6x6 구역 계산
- 짝수/홀수 구역 행에 따른 혼합 작물 배치
- 죽은 호박 재식재
- 6x6 호박이 모두 준비된 경우에만 수확
- 나무와 풀의 체크무늬 배치
- 6x6 내부 지그재그 이동
- 밭 관리와 작물 처리 역할 분리

물주기, 해바라기 파워 수급, 게임의 혼합 재배 기술은 아직 적용하지 않았습니다.

## 파일 구성

```text
Farmer/
|-- main.py      # 실행할 재배 방식 선택
|-- field.py     # 밭 크기, 흙 준비, 6x6 구역 배치와 순회
|-- crop.py      # 현재 칸의 작물 처리
`-- movement.py  # 좌표 이동과 전체 밭 순회
```

각 파일은 다음 방향으로만 연결됩니다.

```text
main.py
  `-- field.py
       |-- crop.py
       `-- movement.py
```

`crop.py`는 밭 크기와 이동 경로를 알지 못합니다. 현재 드론이 서 있는 칸의 작물을 어떻게 처리할지만 결정합니다.

## 실행 방법

게임의 같은 세이브에 다음 이름으로 코드 파일을 만듭니다.

```text
main
field
crop
movement
```

각 파일에 저장소의 코드를 넣은 뒤 `main`을 실행합니다.

실행 모드는 [`Farmer/main.py`](Farmer/main.py)의 `MODE`로 선택합니다.

```python
MODE = "mixed"
```

- `"mixed"`: 호박, 풀/나무, 당근 혼합 밭
- `"pumpkin"`: 밭 시작점의 최대 6x6 구역에서 호박 재배

현재 밭을 유지하기 위해 실행할 때 `clear()`를 호출하지 않습니다.

## 6x6 구역

호박의 최대 수확 배율을 얻을 수 있도록 한 구역의 최대 크기를 6x6으로 제한합니다.

```python
MAX_BLOCK_SIZE = 6


def get_block_size():
	world_size = get_world_size()

	if world_size < MAX_BLOCK_SIZE:
		return world_size

	return MAX_BLOCK_SIZE
```

밭이 6x6보다 작으면 현재 밭 크기를 사용합니다. 밭이 더 크면 여러 구역으로 나눠 처리합니다.

## 혼합 밭 배치

6x6 구역 하나를 큰 타일 하나로 보고 다음 순서를 반복합니다.

```text
짝수 구역 행: 호박 -> 풀/나무 -> 당근
홀수 구역 행: 풀/나무 -> 당근 -> 호박
```

작물은 구역 좌표인 `block_x`, `block_y`로 결정합니다.

```python
def get_mixed_crop(block_x, block_y):
	order = [
		Entities.Pumpkin,
		Entities.Tree,
		Entities.Carrot,
	]
	row_offset = block_y % 2
	return order[(block_x + row_offset) % len(order)]
```

나무 구역 내부는 성장 속도가 감소하지 않도록 풀과 나무를 체크무늬로 배치합니다.

```text
나무  풀  나무  풀
풀  나무  풀  나무
나무  풀  나무  풀
```

## 호박 처리

현재 칸이 죽은 호박이면 수확하지 않고 그 위에 새 호박을 심습니다.

```python
def process_pumpkin():
	current = get_entity_type()

	if current == Entities.Dead_Pumpkin:
		plant(Entities.Pumpkin)
		return False

	if current != Entities.Pumpkin:
		plant(Entities.Pumpkin)
		return False

	return can_harvest()
```

`field.py`는 구역의 모든 칸에서 반환값을 확인합니다. 한 칸이라도 죽었거나 아직 성장 중이면 수확하지 않고 다음 순회에서 다시 검사합니다.

```python
if not process_current_tile(
	Entities.Pumpkin,
	local_x,
	local_y
):
	all_ready = False
```

`all_ready`가 끝까지 `True`인 경우에만 구역 시작점으로 이동해 거대 호박을 수확합니다.

## 이동 방식

각 6x6 구역은 지그재그로 순회합니다.

```text
-> -> -> -> ->
              |
<- <- <- <- <-
|
-> -> -> -> ->
```

한 행이 끝날 때마다 시작 지점으로 돌아가지 않고 바로 다음 행을 반대 방향으로 처리합니다. 현재 구역의 모든 칸을 처리한 뒤 다음 6x6 구역으로 이동합니다.

`move_to()`는 동쪽/서쪽과 북쪽/남쪽의 거리를 각각 비교해 더 가까운 방향으로 이동합니다.

## 현재 범위

현재 코드는 다음 범위까지만 구현되어 있습니다.

- 호박 단일 재배
- 호박, 풀/나무, 당근 혼합 배치
- 죽은 호박 복구 및 거대 호박 수확
- 지그재그 순회

다음 기능은 이후 단계에서 추가할 예정입니다.

- 물주기
- 해바라기 파워 수급
- 혼합 재배 기술 활용
- 멀티 드론 작업 분배
