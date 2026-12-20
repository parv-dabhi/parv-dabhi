import numpy as np


def mean_absolute_error(y_actual, y_predicted):

    error = np.abs(y_actual - y_predicted)

    return np.mean(error)