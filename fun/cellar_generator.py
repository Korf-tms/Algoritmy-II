import numpy as np


def generate_map(rows, cols, rng):
    weights = rng.integers(low=1, high=100, endpoint=True, size=(rows-1, cols-1))

    lines = []
    for i in range(rows - 1):
        for j in range(cols - 1):
            lines.append(f'{(i,j)}\t{(i,j+1)}\t{weights[i, j]}\n')
            lines.append(f'{(i,j)}\t{(i+1,j)}\t{weights[i, j]}\n')

    rng.shuffle(lines)
    return lines


if __name__ == '__main__':
    # change to specify the output file
    output_file = 'out.txt'

    # rectangle sizes, changeable
    rows = 400
    cols = 600

    # change seed for different weight outputs
    seed = 42

    rng = np.random.default_rng(seed)

    blue_dot = rng.integers(low=0, high=cols)
    red_dot = rng.integers(low=0, high=cols)

    header = f'{rows}\n{cols}\n{blue_dot}\n{red_dot}\n'

    edge_list = generate_map(rows, cols, rng)

    with open(output_file, 'w') as out_file:
        out_file.write(header)
        for line in edge_list:
            out_file.write(line)

    print(f'Output written into {output_file}.')
