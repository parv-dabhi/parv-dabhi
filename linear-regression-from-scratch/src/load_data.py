import numpy as np

def load_data():
    data = np.genfromtxt(
        "data/house_data.csv",
        delimiter=",",
        skip_header=1
    )

    X = data[:, 0]
    y = data[:, 1]

    return X, y


if __name__ == "__main__":
    X, y = load_data()

    print("House Areas:", X)
    print("House Prices:", y)
    print("Total Houses:", len(X))