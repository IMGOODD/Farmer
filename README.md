# The Farmer Was Replaced 리팩터링

게임 **The Farmer Was Replaced**의 자동화 코드를 다시 작성하며 리팩터링 과정을 기록하는 프로젝트다.

완성된 구조를 먼저 만드는 것이 아니라 동작하는 코드에서 실제 문제를 찾고, 필요할 때 디자인 패턴과 자료구조를 적용한다. 패턴이 필요하지 않은 단계에서는 단순한 구현을 유지하며, 학습 목적으로 적용한 경우에는 그 이유와 한계를 함께 기록한다.

## 1일차 목표

Grass와 Bush를 수동으로 선택해 같은 필드 순회 로직으로 처리할 수 있게 만드는 것을 목표로 했다.

- `main`: 처리할 작물을 선택하고 프로그램을 실행한다.
- `crop`: 작물을 분류하고 작물별 규칙을 실행한다.
- `movement`: 작물의 종류와 관계없이 필드 전체를 순회한다.

## 진행 과정

처음에는 작물별 파일, Strategy 패턴, Command 패턴과 딕셔너리 매핑까지 미리 설계하려고 했다. 하지만 아직 작물 처리 규칙이 충분히 드러나지 않은 상태에서 구조부터 나누자 코드의 동작보다 파일과 함수의 관계가 더 복잡해졌다.

1일차에는 패턴 적용을 보류하고 다음 세 가지 책임만 분리했다.

1. `main.py`에서 처리할 작물을 결정한다.
2. `crop.py`에서 Grass와 Bush의 처리 방식을 구분한다.
3. `movement.py`에서 전달받은 함수를 필드의 각 타일마다 실행한다.

## 현재 구조

```text
Farmer/
├─ main.py
├─ crop.py
└─ movement.py
```

### main.py

[`main.py`](Farmer/main.py)는 실행 진입점이다. 현재는 `Entities.Grass`를 직접 전달한다.

```python
movement.traverse_field(
	crop.process_tile,
	Entities.Grass
)
```

Bush를 처리하려면 Main의 인자만 수동으로 변경한다.

```python
movement.traverse_field(
	crop.process_tile,
	Entities.Bush
)
```

### crop.py

[`crop.py`](Farmer/crop.py)는 Main에서 받은 엔티티를 분류하고 해당 작물의 처리 함수를 실행한다.

```python
def process_tile(entity):
	if entity == Entities.Grass:
		process_grass()
	elif entity == Entities.Bush:
		process_bush()
```

현재 Grass는 같은 종류의 엔티티가 수확 가능한 상태일 때 수확한다. Bush는 심기를 시도하고, 현재 엔티티가 Bush이면서 수확 가능한 경우 수확한 뒤 다시 심는다.

### movement.py

[`movement.py`](Farmer/movement.py)는 작물의 구체적인 규칙을 알지 못한다. 처리 함수와 엔티티를 인자로 받고, 모든 타일에서 해당 함수를 실행한다.

```python
def traverse_field(process_tile, entity):
	size = get_world_size()
	for y in range(size):
		for x in range(size):
			process_tile(entity)
			move(East)
		move(North)
```

## 실행 흐름

```text
main
  └─ movement.traverse_field(crop.process_tile, entity)
       └─ 각 타일에서 crop.process_tile(entity)
            ├─ Grass → process_grass()
            └─ Bush  → process_bush()
```

`crop.process_tile` 뒤에 괄호를 붙이지 않고 전달하는 것이 중요하다.

```python
crop.process_tile       # 함수 자체를 전달
crop.process_tile(...)  # 즉시 실행한 결과를 전달
```

후자의 함수에 반환값이 없으면 `None`이 Movement에 전달된다.

## 설계 원칙 점검

### SRP: 단일 책임 원칙

Main, Crop, Movement의 변경 이유를 분리했다. 작물 선택, 작물 처리, 필드 이동을 각각 다른 파일이 담당한다.

### OCP: 개방·폐쇄 원칙

아직 충족하지 않는다. 새로운 작물을 추가할 때마다 `crop.process_tile()`의 `if/elif`를 수정해야 한다. 작물 수가 실제로 늘어나 조건문 관리가 문제가 되는 시점에 Strategy 패턴이나 딕셔너리 기반 디스패치를 검토한다.

### DIP: 의존성 역전 원칙

엄밀한 인터페이스 기반 구현은 아니지만, Movement가 Crop을 직접 선택하지 않고 외부에서 처리 함수를 전달받는 방향으로 구성했다.

LSP와 ISP는 현재 상속 관계나 별도의 인터페이스가 없으므로 아직 적용 대상으로 보지 않는다.

## 1일차 결과

- Main에서 `Entities.Grass`와 `Entities.Bush`를 수동으로 교체할 수 있다.
- 작물 처리 규칙을 변경해도 필드 순회 코드는 유지할 수 있다.
- 이동 방식을 변경해도 작물 분류 코드는 유지할 수 있다.
- 디자인 패턴과 별도의 자료구조는 아직 적용하지 않았다.

## 남은 한계

- 작물 선택을 Main에서 직접 변경해야 한다.
- 작물이 추가될수록 `if/elif` 조건문이 길어진다.
- 작물별 심기, 수확, 재파종 규칙을 더 명확히 정의해야 한다.
- 게임 안에서 확인하는 수동 검증에 의존하고 있다.

다음 리팩터링은 미리 정한 패턴이 아니라, 작물을 추가하거나 현재 코드를 실행하면서 발견한 첫 번째 실제 문제를 기준으로 진행한다.
