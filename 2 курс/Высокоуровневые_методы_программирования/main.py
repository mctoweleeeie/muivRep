import sys

INPUT_FILE = 'source_data.txt'
OUTPUT_FILE = 'result.txt'

MIN_TYPES = 1
MAX_TYPES = 4
MIN_COUNT = 1
MAX_COUNT = 2


class InputDataError(Exception):
    class InputDataError(Exception):
        pass

def parse_int_row(line, expected_len, row_name):
    parts = line.split()
    if len(parts) != expected_len:
        raise InputDataError(
            f'{row_name}: ожидалось чисел - {expected_len}, '
            f'получено - {len(parts)}'
        )
    try:
        return [int(value) for value in parts]
    except ValueError:
        raise InputDataError(f'{row_name}: найдено нечисловое значение')


def read_input(file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            lines = [line for line in file.read().splitlines()
                     if line.strip()]
    except FileNotFoundError:
        raise InputDataError(f'файл {file_name} не найден')

    if not lines:
        raise InputDataError('входной файл пуст')

    n = parse_int_row(lines[0], 1, 'строка 1 (N)')[0]
    if not MIN_TYPES <= n <= MAX_TYPES:
        raise InputDataError(
            f'N должно быть от {MIN_TYPES} до {MAX_TYPES}, получено {n}'
        )
    if len(lines) < n + 2:
        raise InputDataError(
            f'ожидалось строк - {n + 2}, получено - {len(lines)}'
        )

    counts = parse_int_row(lines[1], n, 'строка 2 (A)')
    for value in counts:
        if not MIN_COUNT <= value <= MAX_COUNT:
            raise InputDataError(
                f'A[i] должно быть от {MIN_COUNT} до {MAX_COUNT}, '
                f'получено {value}'
            )

    matrix = []
    for i in range(n):
        row = parse_int_row(lines[2 + i], n, f'строка {3 + i} (B)')
        if any(value not in (0, 1) for value in row):
            raise InputDataError(
                f'строка {3 + i}: матрица B должна состоять из 0 и 1'
            )
        matrix.append(row)

    return n, counts, matrix


def possible_reactions(state, matrix):
    n = len(state)
    for i in range(n):
        if state[i] == 0:
            continue
        for j in range(n):
            if matrix[i][j] == 0:
                continue
            needed = 2 if i == j else 1
            if state[j] >= needed:
                new_state = list(state)
                new_state[j] -= 1
                yield tuple(new_state)


def find_outcomes(counts, matrix):
    start = tuple(counts)
    visited = {start}
    outcomes = []
    stack = [(start, possible_reactions(start, matrix), False)]

    while stack:
        state, reactions, has_next = stack[-1]
        next_state = next(reactions, None)
        if next_state is None:
            stack.pop()
            if not has_next:
                outcomes.append(state)
            continue
        stack[-1] = (state, reactions, True)
        if next_state not in visited:
            visited.add(next_state)
            stack.append(
                (next_state, possible_reactions(next_state, matrix), False)
            )

    return outcomes


def write_output(file_name, outcomes):
    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(f'{len(outcomes)}\n')
        for outcome in outcomes:
            file.write(' '.join(str(value) for value in outcome) + '\n')


def main():
    try:
        _, counts, matrix = read_input(INPUT_FILE)
    except InputDataError as error:
        print(f'Ошибка входных данных: {error}')
        sys.exit(1)

    outcomes = find_outcomes(counts, matrix)
    write_output(OUTPUT_FILE, outcomes)
    print(f'Найдено исходов: {len(outcomes)}. '
          f'Результат записан в {OUTPUT_FILE}')


if __name__ == '__main__':
    main()