# Farmer

**The Farmer Was Replaced**에서 Grass와 Bush를 수확하기 위한 1일차 코드다.

## 파일 구성

```text
Farmer/
├─ main.py
├─ crop.py
└─ movement.py
```

- `main.py`: 처리할 작물을 선택하고 프로그램을 실행한다.
- `crop.py`: Grass와 Bush의 심기 및 수확 동작을 처리한다.
- `movement.py`: 필드 전체를 순회하며 각 타일에서 작물 처리 함수를 실행한다.

## 사용 방법

게임의 같은 세이브에 다음 이름으로 코드 창을 만든다.

```text
main
crop
movement
```

각 코드 창에 [`main.py`](Farmer/main.py), [`crop.py`](Farmer/crop.py), [`movement.py`](Farmer/movement.py)의 내용을 넣고 `main`을 실행한다.

> `main()`이 시작될 때 `clear()`가 호출되므로 현재 필드가 모두 초기화된다.

## 작물 선택

기본 설정은 Grass다.

```python
movement.traverse_field(
	crop.process_tile,
	Entities.Grass
)
```

Bush를 심고 수확하려면 `main.py`의 `Entities.Grass`를 `Entities.Bush`로 변경한다.

```python
movement.traverse_field(
	crop.process_tile,
	Entities.Bush
)
```

## 실행 흐름

```text
main
  └─ movement.traverse_field(process_tile, entity)
       └─ 필드의 각 타일에서 crop.process_tile(entity) 실행
            ├─ Entities.Grass → process_grass()
            └─ Entities.Bush  → process_bush()
```

`movement.traverse_field()`는 필드 크기만큼 동쪽으로 이동하고, 한 줄이 끝나면 북쪽으로 이동한다. 전체 필드를 순회한 후 `main.py`의 `while True`에 의해 같은 작업을 반복한다.

## 현재 작물 동작

### Grass

현재 타일이 Grass이고 수확 가능한 상태라면 수확한다.

```python
def process_grass():
	current = get_entity_type()

	if current != Entities.Grass:
		return

	if can_harvest():
		harvest()
```

### Bush

현재 타일에 Bush 심기를 시도한다. 이미 Bush가 있고 수확 가능한 상태라면 수확한 후 다시 Bush를 심는다.

```python
def process_bush():
	current = get_entity_type()

	plant(Entities.Bush)

	if current != Entities.Bush:
		return

	if can_harvest():
		harvest()
		plant(Entities.Bush)
```

프로그램은 무한 반복되므로 실행을 끝내려면 게임에서 직접 중지해야 한다.
