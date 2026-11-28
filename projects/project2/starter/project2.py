"""
project2.py -- YOUR WORK for Project 2.

You do ONE of the two choices.  Set TRACK below to the choice you made, then
fill in every function marked TODO in that choice; leave the other choice
alone.  Each unfinished function raises NotImplementedError; runproject2.py
reports those steps as "not implemented yet" and carries on with the rest, so
you can work through your choice in order and run the driver as often as you
like.

Rules for this file:
  * NumPy only (plus Python itself).  No scikit-learn, no scipy, no pandas.
  * Choice 1: the one np.linalg routine that solves anything is
    np.linalg.solve, in fit() and inverse().  No np.linalg.lstsq, no
    np.linalg.inv.  np.linalg.norm is fine.
  * Choice 2: np.linalg.norm is fine.  The eigenvalue machinery is provided,
    as top_eigenpairs(); do not call np.linalg.eig, eigh or svd yourself.
  * Definitions only -- nothing should run or print when the file is imported.
    The TRACK line below is the one exception, and it only sets a name.
  * Do not change a function's name or the arguments it takes: runproject2.py
    calls them by name.

Name:
Generative AI used (tool and what for, or "none"):
"""

import numpy as np


# Which choice are you doing?  Exactly one of:
#     "houses"      Choice 1 -- predicting house prices by least squares
#     "eigencats"   Choice 2 -- eigencats
# runproject2.py runs only this choice, and only this choice is graded.
TRACK = ""


# ==========================================================================
# Choice 1 -- predicting house prices        (TRACK = "houses")
# ==========================================================================

def design_matrix(X):
    """The matrix A of the linear model: a column of ones, then X.

    X   an m x p array: one row per house, one column per feature

    Returns the m x (p + 1) array A whose first column is all ones and whose
    remaining columns are the columns of X.  Row i of A is [1, x_i1, ..., x_ip],
    as in matrix unit Sec. 49.4, where the rows were [1, t_i].

    np.ones and np.column_stack do it in one line.
    """
    # TODO (Step 1.1)
    raise NotImplementedError


def normal_equations(A, b):
    """The normal equations  A^T A x = A^T b  (matrix unit Sec. 47.3).

    Returns (M, v), where M = A^T A is (p + 1) x (p + 1) and v = A^T b has
    p + 1 entries.  In NumPy, A.T is the transpose and @ multiplies matrices.
    """
    # TODO (Step 1.2)
    raise NotImplementedError


def fit(X, y):
    """The least-squares coefficients of the model

        price  ~  c_0 + c_1 x_1 + ... + c_p x_p.

    Build A with design_matrix, form the normal equations with
    normal_equations, and solve them with np.linalg.solve(M, v), which
    returns the solution x of the square system M x = v.  Returns the array
    coef = [c_0, c_1, ..., c_p].
    """
    # TODO (Step 1.3)
    raise NotImplementedError


def predict(X, coef):
    """The model's predictions  y_hat = A coef,  where A = design_matrix(X).

    Returns an array with one predicted price per row of X.
    """
    # TODO (Step 1.4)
    raise NotImplementedError


def rmse(y, y_hat):
    """The root-mean-square error  sqrt( (1/m) * sum of (y_i - y_hat_i)^2 ),

    which is  ||y - y_hat|| / sqrt(m).  Here m = len(y), the number of houses
    being scored.  Returns a number.
    """
    # TODO (Step 1.5)
    raise NotImplementedError


def r_squared(y, y_hat):
    """The coefficient of determination

        R^2  =  1 - ||y - y_hat||^2 / ||y - y_bar||^2,

    where y_bar is the vector whose every entry is the mean of y.
    Returns a number, at most 1.  Use this formula, not the cos^2 one of the
    walkthrough: that one holds only on the houses the model was fitted to.
    """
    # TODO (Step 1.5)
    raise NotImplementedError


def inverse(M):
    """The inverse of the square matrix M (matrix unit Sec. 51.4).

    Column j of the inverse is the solution z of  M z = e_j,  where e_j is
    column j of the identity matrix.  So: solve n systems with
    np.linalg.solve, and put the solutions side by side as columns.

    Returns the n x n inverse.  Do not use np.linalg.inv.
    """
    # TODO (Step 1.6)
    raise NotImplementedError


def standard_errors(X, y, coef):
    """The standard error of each coefficient (see "Reading a regression").

    With A = design_matrix(X), m rows and n columns, and r = y - A coef:

        s^2   =  ||r||^2 / (m - n)
        se_j  =  sqrt( s^2 * [ (A^T A)^{-1} ]_jj )

    where [ . ]_jj is the j-th diagonal entry.  Use your inverse().
    Returns the array [se_0, se_1, ..., se_p].
    """
    # TODO (Step 1.6)
    raise NotImplementedError


# ==========================================================================
# Choice 2 -- eigencats                      (TRACK = "eigencats")
# ==========================================================================

def to_vectors(images):
    """Turn every picture into a vector.

    images   an array of shape (N, h, w): N pictures of h x w pixels

    Returns the N x (h*w) array X whose row i is picture i, read row by row:
    the first w entries are the picture's top row of pixels, the next w its
    second row, and so on.  .reshape does it in one line.
    """
    # TODO (Step 2.1)
    raise NotImplementedError


def center(X):
    """Subtract the mean picture.

    X   N x d, one picture per row

    Returns (Xc, mu): mu is the mean of the rows of X (a vector of d numbers,
    the "mean cat"), and Xc = X - mu, the same rows with mu subtracted from
    each.  X.mean(axis=0) averages down each column.
    """
    # TODO (Step 2.2)
    raise NotImplementedError


def top_eigenpairs(M, k):
    """PROVIDED -- do not change.  The k largest eigenvalues of a symmetric
    matrix M, and unit eigenvectors that go with them.

    Returns (lam, V):
      lam   the k largest eigenvalues, largest first
      V     a matrix with k columns: V[:, i] is a unit eigenvector for lam[i],
            and the columns are mutually orthogonal

    This is the one piece of machinery you are given.  Finding eigenvalues of
    a large matrix is done by iteration, not by solving the characteristic
    polynomial (see "What the computer does for you" in the handout).

    If v is a unit eigenvector, so is -v, and different computers can return
    either one.  So each column is flipped, if need be, to make its entry of
    largest size positive: then everyone gets the same signs.
    """
    lam, V = np.linalg.eigh(M)
    order = np.argsort(lam)[::-1][:k]
    lam, V = lam[order], V[:, order]
    biggest = np.abs(V).argmax(axis=0)
    V = V * np.sign(V[biggest, np.arange(V.shape[1])])
    return lam, V


def eigencats(Xc, k):
    """The first k eigencats, and their eigenvalues.

    Xc   N x d, the centered pictures, one per row

    The eigencats are the top unit eigenvectors of the d x d covariance matrix
    C = Xc^T Xc / N.  With d = 4096, do NOT build C.  Use the small N x N
    matrix instead (Step 2.3 explains why this works):

      1. G = Xc Xc^T / N
      2. lam, V = top_eigenpairs(G, k)
      3. E = Xc^T V       -- column i is an eigenvector of C, for lam[i]
      4. divide each column of E by its length, so that it is a unit vector

    Returns (E, lam): E is d x k with the eigencats as its columns, and lam
    holds the k eigenvalues, largest first.
    """
    # TODO (Step 2.3)
    raise NotImplementedError


def project(X, mu, E):
    """The coordinates of pictures along the eigencats.

    X    N x d pictures, one per row (or a single picture, a vector of d)
    mu   the mean cat
    E    d x k, the eigencats as columns, orthonormal

    The coordinate of picture x along eigencat e_i is the dot product
    e_i . (x - mu).  All of them at once:  C = (X - mu) E.
    Returns C, N x k (or a vector of k for a single picture).
    """
    # TODO (Step 2.4)
    raise NotImplementedError


def reconstruct(C, mu, E):
    """Rebuild pictures from their coordinates:

        x_hat  =  mu + c_1 e_1 + c_2 e_2 + ... + c_k e_k,

    for every row of C at once:  X_hat = mu + C E^T.
    Returns X_hat, N x d (or a vector of d for a single row of coordinates).
    """
    # TODO (Step 2.5)
    raise NotImplementedError


def explained_variance(lam, Xc):
    """The fraction of the total variance captured by the first 1, 2, ..., k
    eigencats.

    The total variance is the sum of the squares of all the entries of Xc,
    divided by N (the number of rows); it is also the sum of ALL the
    eigenvalues of C (Step 2.6).  Returns the array whose entry i is

        (lam[0] + lam[1] + ... + lam[i]) / total.

    np.cumsum adds up running totals.
    """
    # TODO (Step 2.6)
    raise NotImplementedError
