.. _engineering-mathematics-linear-algebra:

==================================================
Linear Algebra and Vector Space Fundamentals
==================================================

.. figure:: assets/matrix-rank-and-echelon-reduction.svg
   :alt: Elementary row operations transform a matrix into row echelon form, isolating pivot columns to compute rank, and augmented elimination derives the matrix inverse.
   :align: center
   :width: 100%
   :class: topic-infographic

   Elementary row operations isolate pivot entries to determine matrix rank and compute inverse matrices.

Overview
--------

Linear algebra provides the mathematical language for multidimensional systems,
transformations, and computational physics. From structural mechanics and dynamic
circuit modeling to graphics pipelines and machine learning embeddings, engineering
systems rely on matrix decompositions to solve simultaneous constraints, decouple
differential equations, and analyze stability.

This guide develops the core principles of matrix taxonomy, determinants, matrix rank,
row reduction, linear system solvability, vector spaces, coordinate transformations,
eigensystems, Jordan normal form, and quadratic form geometry.

Matrix Fundamentals and Taxonomy
--------------------------------

.. figure:: assets/matrix-types-and-structure.svg
   :alt: Structural classification of matrices showing m-by-n element indexing alongside row, column, rectangular, square, zero, diagonal, scalar, identity, upper triangular, and lower triangular matrix forms.
   :align: center
   :width: 100%
   :class: topic-infographic

   Matrix indexing (:math:`m \times n`) and structural taxonomy of core matrix types.

A **matrix** is a rectangular array of real or complex numbers arranged in :math:`m` rows and
:math:`n` columns, written as an :math:`m \times n` **order** matrix :math:`A = [a_{ij}]`, where
:math:`a_{ij}` denotes the entry in the :math:`i`-th row and :math:`j`-th column:

.. math::

   A = \begin{bmatrix}
   a_{11} & a_{12} & \dots & a_{1n} \\
   a_{21} & a_{22} & \dots & a_{2n} \\
   \vdots & \vdots & \ddots & \vdots \\
   a_{m1} & a_{m2} & \dots & a_{mn}
   \end{bmatrix}

Core Matrix Types
~~~~~~~~~~~~~~~~~

Matrices are classified by their dimensions and sparsity patterns:

.. list-table:: Structural Classification of Matrices
   :header-rows: 1
   :widths: 22 42 36

   * - Matrix Type
     - Defining Condition
     - Representative Example
   * - **Row Matrix**
     - Single row (:math:`1 \times n`)
     - :math:`\begin{bmatrix} 1 & 2 & 3 & 4 \end{bmatrix}`
   * - **Column Matrix**
     - Single column (:math:`m \times 1`)
     - :math:`\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}`
   * - **Rectangular Matrix**
     - Row count differs from column count (:math:`m \ne n`)
     - :math:`\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}`
   * - **Square Matrix**
     - Equal rows and columns (:math:`m = n`)
     - :math:`\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}`
   * - **Zero (Null) Matrix**
     - Every entry equals zero (:math:`a_{ij} = 0`)
     - :math:`\begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}`
   * - **Diagonal Matrix**
     - Square matrix with :math:`a_{ij} = 0` for all :math:`i \ne j`
     - :math:`\operatorname{diag}(2, -1, 5)`
   * - **Scalar Matrix**
     - Diagonal matrix with equal diagonal entries (:math:`a_{ii} = c`)
     - :math:`\operatorname{diag}(5, 5, 5) = 5 I_3`
   * - **Identity (Unit) Matrix**
     - Scalar matrix with :math:`a_{ii} = 1` (:math:`I_n`)
     - :math:`\operatorname{diag}(1, 1, 1)`
   * - **Upper Triangular Matrix**
     - Square matrix with all entries below main diagonal zero (:math:`a_{ij} = 0` for :math:`i > j`)
     - :math:`\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 0 & 6 \end{bmatrix}`
   * - **Lower Triangular Matrix**
     - Square matrix with all entries above main diagonal zero (:math:`a_{ij} = 0` for :math:`i < j`)
     - :math:`\begin{bmatrix} 1 & 0 & 0 \\ 2 & 3 & 0 \\ 4 & 5 & 6 \end{bmatrix}`

Matrix Rank and Row Echelon Form
--------------------------------

The **rank** of a matrix :math:`A \in \mathbb{R}^{m \times n}` represents the number of
linearly independent row vectors (or column vectors) it contains. Geometrically,
the rank equals the dimension of the subspace spanned by its rows or columns:

.. math::

   \operatorname{rank}(A) = \dim(\operatorname{row}(A)) = \dim(\operatorname{col}(A)) \le \min(m, n)

Elementary Row Operations
~~~~~~~~~~~~~~~~~~~~~~~~~

To compute the rank and simplify linear relationships, apply three reversible
**elementary row operations** that preserve the row space and solution set:

1. **Row Swap**: Interchange row :math:`i` and row :math:`j` (:math:`R_i \leftrightarrow R_j`).
2. **Row Scaling**: Multiply row :math:`i` by a non-zero scalar :math:`k \ne 0` (:math:`R_i \leftarrow k R_i`).
3. **Row Addition**: Add a scalar multiple of row :math:`j` to row :math:`i` (:math:`R_i \leftarrow R_i + k R_j`).

Step-by-Step Echelon Reduction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider the :math:`3 \times 3` matrix:

.. math::

   A = \begin{bmatrix}
   1 & 2 & 1 \\
   2 & 4 & 2 \\
   1 & 1 & 0
   \end{bmatrix}

Apply row operations to eliminate entries below the leading diagonal:

1. Eliminate the first column entries in rows 2 and 3:

   .. math::

      R_2 \leftarrow R_2 - 2R_1, \quad R_3 \leftarrow R_3 - R_1 \implies
      \begin{bmatrix}
      1 & 2 & 1 \\
      0 & 0 & 0 \\
      0 & -1 & -1
      \end{bmatrix}

2. Swap rows 2 and 3 to position the non-zero row above the zero row, then scale by :math:`-1`:

   .. math::

      R_2 \leftrightarrow R_3, \quad R_2 \leftarrow -R_2 \implies
      \begin{bmatrix}
      1 & 2 & 1 \\
      0 & 1 & 1 \\
      0 & 0 & 0
      \end{bmatrix}

3. Eliminate above the second pivot (:math:`R_1 \leftarrow R_1 - 2R_2`):

   .. math::

      \operatorname{RREF}(A) =
      \begin{bmatrix}
      1 & 0 & -1 \\
      0 & 1 & 1 \\
      0 & 0 & 0
      \end{bmatrix}

Two non-zero pivot rows remain. Therefore, :math:`\operatorname{rank}(A) = 2`. The third row
vanished because the original second row was an exact scalar multiple of the first
(:math:`R_2 = 2R_1`).

Matrix Inversion via Gauss-Jordan Elimination
---------------------------------------------

For an :math:`n \times n` square matrix :math:`A`, an inverse :math:`A^{-1}` exists if and only if
:math:`A` has full rank (:math:`\operatorname{rank}(A) = n`, or :math:`\det(A) \ne 0`).
The Gauss-Jordan elimination algorithm computes :math:`A^{-1}` by augmenting :math:`A` with
the :math:`n \times n` identity matrix :math:`I` and reducing the left block to :math:`I`:

.. math::

   [ A \mid I ] \xrightarrow{\text{Elementary Row Operations}} [ I \mid A^{-1} ]

Inversion Walkthrough
~~~~~~~~~~~~~~~~~~~~~

Find the inverse of the :math:`2 \times 2` coefficient matrix:

.. math::

   A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}

Construct the augmented system:

.. math::

   [ A \mid I ] = \left[\begin{array}{cc|cc}
   2 & 1 & 1 & 0 \\
   1 & 1 & 0 & 1
   \end{array}\right]

1. Swap rows to obtain a leading 1 in the upper left:

   .. math::

      R_1 \leftrightarrow R_2 \implies
      \left[\begin{array}{cc|cc}
      1 & 1 & 0 & 1 \\
      2 & 1 & 1 & 0
      \end{array}\right]

2. Eliminate entry below the pivot (:math:`R_2 \leftarrow R_2 - 2R_1`):

   .. math::

      \left[\begin{array}{cc|cc}
      1 & 1 & 0 & 1 \\
      0 & -1 & 1 & -2
      \end{array}\right]

3. Scale row 2 by :math:`-1` (:math:`R_2 \leftarrow -R_2`), then eliminate above the pivot (:math:`R_1 \leftarrow R_1 - R_2`):

   .. math::

      \left[\begin{array}{cc|cc}
      1 & 0 & 1 & -1 \\
      0 & 1 & -1 & 2
      \end{array}\right]

The right block now contains the inverse:

.. math::

   A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}

Verification confirms :math:`A A^{-1} = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I`.
If row reduction produces a zero row in the left block, :math:`A` is singular and has no inverse.

Normal Form and PAQ Equivalence Decomposition
---------------------------------------------

Any :math:`m \times n` matrix :math:`A` of rank :math:`r` can be transformed into a canonical
block diagonal **normal form** through pre-multiplication by an invertible matrix :math:`P \in \mathbb{R}^{m \times m}`
(representing cumulative elementary row operations) and post-multiplication by an invertible
matrix :math:`Q \in \mathbb{R}^{n \times n}` (representing elementary column operations):

.. math::

   P A Q = \begin{bmatrix}
   I_r & 0 \\
   0 & 0
   \end{bmatrix}

Where :math:`I_r` is the :math:`r \times r` identity matrix.

Equivalence Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~

Consider the rank-1 matrix:

.. math::

   A = \begin{bmatrix}
   1 & 2 & 3 \\
   2 & 4 & 6
   \end{bmatrix}

1. Apply row operation :math:`R_2 \leftarrow R_2 - 2R_1`:

   .. math::

      P_1 A = \begin{bmatrix} 1 & 0 \\ -2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{bmatrix}

2. Apply column operations :math:`C_2 \leftarrow C_2 - 2C_1` and :math:`C_3 \leftarrow C_3 - 3C_1`:

   .. math::

      P A Q = \begin{bmatrix} 1 & 0 \\ -2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix} \begin{bmatrix} 1 & -2 & -3 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}

The normal form demonstrates that two matrices of the same dimension are equivalent if and
only if they share the exact same rank.

Determinants, Minors, Cofactors, and Adjoint
--------------------------------------------

.. figure:: assets/determinants-cofactors-and-adjoint.svg
   :alt: Determinant expansion for 2x2 and 3x3 matrices, minor and cofactor sign checkerboard, and classical adjoint matrix inversion formula.
   :align: center
   :width: 100%
   :class: topic-infographic

   Cofactor expansion, minor-cofactor sign alternation, and classical adjoint matrix inversion.

The **determinant** of a square matrix :math:`A \in \mathbb{R}^{n \times n}`, denoted :math:`|A|` or
:math:`\det(A)`, is a scalar invariant that measures oriented volume scaling under the linear map
:math:`x \mapsto Ax` and determines whether :math:`A` is invertible (:math:`\det(A) \ne 0`).

- **2×2 Determinant**:

  .. math::

     A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \implies |A| = ad - bc

- **3×3 Determinant (Cofactor Expansion along Row 1)**:

  .. math::

     |A| = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})

Properties of Determinants
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Transpose Invariance**: :math:`|A| = |A^T|`.
2. **Row or Column Swap**: Interchanging any two rows (or columns) negates the determinant sign.
3. **Proportional Rows or Columns**: If two rows (or columns) are identical or proportional, :math:`|A| = 0`.
4. **Scalar Row/Column Scaling**: Multiplying a single row (or column) by :math:`k` multiplies :math:`|A|` by :math:`k` (and :math:`|kA| = k^n |A|` for an :math:`n \times n` matrix).
5. **Row/Column Addition Invariance**: Adding a multiple of one row (or column) to another leaves :math:`|A|` unchanged.
6. **Multiplicativity**: :math:`|AB| = |A|\,|B|`.
7. **Identity Determinant**: :math:`|I_n| = 1`.

Minors, Cofactors, and Classical Adjoint
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Minor (:math:`M_{ij}`)**: The determinant of the :math:`(n-1) \times (n-1)` submatrix obtained by
  deleting row :math:`i` and column :math:`j` of :math:`A`.
- **Cofactor (:math:`C_{ij}`)**: The signed minor:

  .. math::

     C_{ij} = (-1)^{i+j} M_{ij}

- **Adjoint (:math:`\operatorname{adj} A`)**: The transpose of the cofactor matrix :math:`C = [C_{ij}]`,
  such that :math:`A (\operatorname{adj} A) = (\operatorname{adj} A) A = |A| I`. When :math:`|A| \ne 0`:

  .. math::

     A^{-1} = \frac{1}{|A|} \operatorname{adj} A

**Example**: For :math:`A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}`, :math:`|A| = (1)(4) - (2)(3) = -2`.
The cofactor matrix is :math:`C = \begin{bmatrix} 4 & -3 \\ -2 & 1 \end{bmatrix}`, so
:math:`\operatorname{adj} A = C^T = \begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}` and
:math:`A^{-1} = -\frac{1}{2}\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix} = \begin{bmatrix} -2 & 1 \\ 3/2 & -1/2 \end{bmatrix}`.

Linear System Solvability and the Rouché-Capelli Theorem
------------------------------------------------------------------

.. figure:: assets/linear-systems-consistency-and-solutions.svg
   :alt: The Rouché-Capelli theorem compares rank(A) with rank([A|b]) to classify systems as inconsistent, unique, or underdetermined with free variables.
   :align: center
   :width: 100%
   :class: topic-infographic

   Solvability classification of linear systems based on coefficient and augmented matrix ranks.

For any linear system :math:`A x = b` with :math:`n` unknowns, consistency is governed by the
**Rouché-Capelli Theorem**:

1. **Consistent System**: A solution exists if and only if the rank of the coefficient matrix
   equals the rank of the augmented matrix:

   .. math::

      \operatorname{rank}(A) = \operatorname{rank}([A \mid b])

   - **Unique Solution**: When :math:`\operatorname{rank}(A) = \operatorname{rank}([A \mid b]) = n`, every column contains
     a pivot. No free variables exist.
   - **Infinitely Many Solutions**: When :math:`\operatorname{rank}(A) = \operatorname{rank}([A \mid b]) = r < n`,
     there are :math:`n - r` free variables that parameterize the solution space.

2. **Inconsistent System (No Solution)**: When :math:`\operatorname{rank}(A) < \operatorname{rank}([A \mid b])`, row
   reduction generates a contradictory row of the form:

   .. math::

      [ 0 \quad 0 \quad \dots \quad 0 \mid c ], \quad c \ne 0

Inconsistency Example
~~~~~~~~~~~~~~~~~~~~~

Consider the pair of lines:

.. math::

   \begin{cases}
   x + y = 2 \\
   2x + 2y = 5
   \end{cases}

Form the augmented matrix and reduce row 2:

.. math::

   [ A \mid b ] = \left[\begin{array}{cc|c}
   1 & 1 & 2 \\
   2 & 2 & 5
   \end{array}\right]
   \xrightarrow{R_2 \leftarrow R_2 - 2R_1}
   \left[\begin{array}{cc|c}
   1 & 1 & 2 \\
   0 & 0 & 1
   \end{array}\right]

Here, :math:`\operatorname{rank}(A) = 1`, while :math:`\operatorname{rank}([A \mid b]) = 2`. The second row asserts
:math:`0x + 0y = 1`, which is impossible. Geometrically, these equations describe two distinct parallel
lines that never intersect.

Homogeneous and Non-Homogeneous Linear Systems
----------------------------------------------

Homogeneous Systems (:math:`A x = 0`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A homogeneous system always possesses the **trivial solution** :math:`x = 0`.
Non-trivial (non-zero) solutions exist if and only if the columns of :math:`A` are linearly
dependent, meaning:

.. math::

   \operatorname{rank}(A) < n

When :math:`A` is square (:math:`n \times n`), non-trivial solutions exist if and only if :math:`\det(A) = 0`.

**Example**:

.. math::

   \begin{cases}
   x + y = 0 \\
   2x + 2y = 0
   \end{cases}
   \implies x + y = 0 \implies y = -x

Here :math:`\operatorname{rank}(A) = 1 < 2`. The solution space is the one-dimensional subspace
spanned by :math:`\begin{bmatrix} 1 \\ -1 \end{bmatrix}`:

.. math::

   x = c \begin{bmatrix} 1 \\ -1 \end{bmatrix}, \quad c \in \mathbb{R}

Non-Homogeneous Systems (:math:`A x = b`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The general solution of a consistent non-homogeneous system is the sum of any single particular
solution :math:`x_p` and the complete nullspace solution :math:`x_h` of the corresponding homogeneous system:

.. math::

   x = x_p + x_h, \quad \text{where } A x_p = b \text{ and } A x_h = 0

This shows that the solution set of :math:`A x = b` is an **affine subspace** parallel to :math:`\operatorname{null}(A)`.

Vector Spaces, Subspaces, Basis, and Dimension
----------------------------------------------

.. figure:: assets/vector-spaces-subspaces-and-basis.svg
   :alt: Vector space axioms, subspace closure conditions through the origin, linear combinations, and minimal spanning basis defining dimension.
   :align: center
   :width: 100%
   :class: topic-infographic

   Vector space structure: closure axioms, subspace tests, linear combinations, and basis dimension.

A **vector space** :math:`V` over a scalar field :math:`F` (typically :math:`\mathbb{R}` or :math:`\mathbb{C}`)
is a non-empty set equipped with **vector addition** (:math:`u + v \in V`) and **scalar multiplication**
(:math:`\alpha u \in V`) satisfying eight axioms for all :math:`u, v, w \in V` and :math:`\alpha, \beta \in F`:

1. **Addition Closure**: :math:`u + v \in V`.
2. **Addition Associativity**: :math:`(u + v) + w = u + (v + w)`.
3. **Additive Identity**: There exists :math:`0 \in V` such that :math:`u + 0 = u`.
4. **Additive Inverse**: For each :math:`u \in V`, there exists :math:`-u \in V` such that :math:`u + (-u) = 0`.
5. **Distributivity over Vector Addition**: :math:`\alpha(u + v) = \alpha u + \alpha v`.
6. **Distributivity over Scalar Addition**: :math:`(\alpha + \beta)u = \alpha u + \beta u`.
7. **Scalar Multiplication Associativity**: :math:`\alpha(\beta u) = (\alpha\beta)u`.
8. **Scalar Multiplicative Identity**: :math:`1 \cdot u = u`.

Common engineering vector spaces include :math:`\mathbb{R}^n` (Euclidean :math:`n`-tuples),
:math:`P_n(\mathbb{R})` (polynomials of degree :math:`\le n`), :math:`M_{m\times n}(\mathbb{R})`
(:math:`m \times n` matrices), and :math:`C[a, b]` (continuous real-valued functions on :math:`[a, b]`).

Subspaces and Linear Combinations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A non-empty subset :math:`W \subseteq V` is a **subspace** of :math:`V` if and only if it passes three checks:

1. :math:`0 \in W` (equivalently, :math:`W \ne \emptyset` and contains the origin).
2. **Closed under addition**: :math:`u, v \in W \implies u + v \in W`.
3. **Closed under scalar multiplication**: :math:`u \in W, \, \alpha \in F \implies \alpha u \in W`.

For example, :math:`W = \{ (x, y, z) \in \mathbb{R}^3 \mid x + y + z = 0 \}` is a 2D plane passing
through the origin and forms a subspace of :math:`\mathbb{R}^3`.

A vector :math:`v \in V` is a **linear combination** of :math:`\{v_1, \dots, v_n\} \subseteq V` if
:math:`v = \alpha_1 v_1 + \alpha_2 v_2 + \dots + \alpha_n v_n` for scalars :math:`\alpha_i \in F`.
The set of all linear combinations of :math:`S` is its **span**, :math:`\operatorname{span}(S)`.

Basis and Dimension
~~~~~~~~~~~~~~~~~~~

A set of vectors :math:`B = \{v_1, v_2, \dots, v_n\}` in :math:`V` is a **basis** of :math:`V` if:

1. :math:`B` is **linearly independent**.
2. :math:`\operatorname{span}(B) = V` (every vector in :math:`V` has a unique representation in :math:`B`).

While a vector space admits infinitely many bases, every basis of :math:`V` has the exact same number
of vectors, called the **dimension** :math:`\dim(V)`. For instance, :math:`\dim(\mathbb{R}^3) = 3` with
standard basis :math:`\{e_1, e_2, e_3\}`, and :math:`\dim(P_2(\mathbb{R})) = 3` with basis :math:`\{1, x, x^2\}`.

Linear Transformations and the Rank-Nullity Theorem
---------------------------------------------------

.. figure:: assets/linear-transformation-and-rank-nullity.svg
   :alt: A linear transformation maps a domain space into a codomain space, compressing the kernel to zero and spanning the image.
   :align: center
   :width: 100%
   :class: topic-infographic

   Subspace mapping under a linear transformation T(x) = Ax and the conservation of dimensions.

A function :math:`T: V \to W` between real vector spaces is a **linear transformation** if it
preserves vector addition and scalar multiplication:

.. math::

   T(u + v) = T(u) + T(v), \quad T(c u) = c T(u), \quad \forall u, v \in V, \, c \in \mathbb{R}

Matrix Representation
~~~~~~~~~~~~~~~~~~~~~

Every linear transformation :math:`T: \mathbb{R}^n \to \mathbb{R}^m` can be represented as multiplication
by an :math:`m \times n` matrix :math:`A`, where each column of :math:`A` is the image of a standard basis vector:

.. math::

   A = \begin{bmatrix} T(e_1) & T(e_2) & \dots & T(e_n) \end{bmatrix}

**Example**: For :math:`T(x, y) = (2x + y, \, x - y)`:

.. math::

   T\left(\begin{bmatrix} 1 \\ 0 \end{bmatrix}\right) = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \quad
   T\left(\begin{bmatrix} 0 \\ 1 \end{bmatrix}\right) = \begin{bmatrix} 1 \\ -1 \end{bmatrix}
   \implies A = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}

Composition of linear transformations corresponds directly to matrix multiplication:
:math:`(S \circ T)(x) = S(T(x)) = B(A x) = (BA)x`.

Kernel, Image, and Rank-Nullity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Kernel (Nullspace)**: The set of all vectors in :math:`V` mapped to the zero vector in :math:`W`:

  .. math::

     \ker(T) = \{ x \in V \mid T(x) = 0 \}

- **Image (Range / Column Space)**: The set of all output vectors in :math:`W` reachable from :math:`V`:

  .. math::

     \operatorname{im}(T) = \{ T(x) \mid x \in V \} = \operatorname{col}(A)

The **Rank-Nullity Theorem** proves that the dimension of the domain is conserved between the
dimensions compressed into the origin and the dimensions preserved in the image:

.. math::

   \dim(\ker T) + \dim(\operatorname{im} T) = \dim(V) \iff \operatorname{nullity}(A) + \operatorname{rank}(A) = n

Vector Independence and Orthogonal Transformations
--------------------------------------------------

Linear Independence
~~~~~~~~~~~~~~~~~~~

A set of vectors :math:`\{v_1, v_2, \dots, v_k\}` is **linearly independent** if the only linear
combination yielding the zero vector is the trivial combination:

.. math::

   c_1 v_1 + c_2 v_2 + \dots + c_k v_k = 0 \implies c_1 = c_2 = \dots = c_k = 0

In :math:`\mathbb{R}^2`, two vectors are independent if and only if they are not collinear (neither is a
scalar multiple of the other). For example, :math:`(1, 0)` and :math:`(0, 1)` are independent, while
:math:`(1, 2)` and :math:`(2, 4)` are dependent because :math:`(2, 4) = 2(1, 2)`.

Orthogonal Matrices
~~~~~~~~~~~~~~~~~~~

A square real matrix :math:`Q \in \mathbb{R}^{n \times n}` is **orthogonal** if its transpose equals its inverse:

.. math::

   Q^T Q = I \iff Q^{-1} = Q^T

Orthogonal transformations represent **rigid isometries** (pure rotations and reflections).
They preserve vector lengths (Euclidean norms) and angles (inner products):

.. math::

   \|Q x\|^2 = (Q x)^T (Q x) = x^T Q^T Q x = x^T I x = \|x\|^2

Planar Rotation Matrix
~~~~~~~~~~~~~~~~~~~~~~

A standard 2D counter-clockwise rotation by angle :math:`\theta` is given by:

.. math::

   Q = \begin{bmatrix}
   \cos\theta & -\sin\theta \\
   \sin\theta & \cos\theta
   \end{bmatrix}

Checking the orthogonality condition:

.. math::

   Q^T Q = \begin{bmatrix}
   \cos\theta & \sin\theta \\
   -\sin\theta & \cos\theta
   \end{bmatrix}
   \begin{bmatrix}
   \cos\theta & -\sin\theta \\
   \sin\theta & \cos\theta
   \end{bmatrix}
   = \begin{bmatrix}
   \cos^2\theta + \sin^2\theta & 0 \\
   0 & \sin^2\theta + \cos^2\theta
   \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}

The columns of an orthogonal matrix form an orthonormal basis: each has unit length, and any two
distinct columns are orthogonal (:math:`q_i \cdot q_j = \delta_{ij}`).

Eigenvalues, Eigenvectors, and the Cayley-Hamilton Theorem
----------------------------------------------------------

.. figure:: assets/eigenvalues-and-quadratic-forms.svg
   :alt: Spectral theory principles: eigenvector action Av = lambda v, Cayley-Hamilton matrix polynomial evaluation, and quadratic form definiteness surfaces.
   :align: center
   :width: 100%
   :class: topic-infographic

   Eigenvalue mechanics, Cayley-Hamilton inverse computation, and quadratic form geometric classification.

An **eigenvector** of a square matrix :math:`A` is a non-zero vector :math:`v` that changes only by
a scalar scaling factor :math:`\lambda` (the **eigenvalue**) when multiplied by :math:`A`:

.. math::

   A v = \lambda v \iff (A - \lambda I)v = 0, \quad v \ne 0

Because :math:`v \ne 0`, the matrix :math:`(A - \lambda I)` must be singular, yielding the
**characteristic equation**:

.. math::

   \det(A - \lambda I) = 0

Eigenvalue Computation Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Find the eigenvalues and eigenvectors of:

.. math::

   A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}

1. Evaluate the characteristic determinant:

   .. math::

      \det(A - \lambda I) = \begin{vmatrix} 2 - \lambda & 1 \\ 1 & 2 - \lambda \end{vmatrix}
      = (2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0

2. Factoring yields :math:`(\lambda - 3)(\lambda - 1) = 0 \implies \lambda_1 = 3, \, \lambda_2 = 1`.

3. For :math:`\lambda_1 = 3`:

   .. math::

      (A - 3I)v = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
      \implies -x + y = 0 \implies v_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}

4. For :math:`\lambda_2 = 1`:

   .. math::

      (A - I)v = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
      \implies x + y = 0 \implies v_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}

Notice that :math:`v_1 \cdot v_2 = (1)(1) + (1)(-1) = 0`. Because :math:`A` is real symmetric (:math:`A = A^T`),
its eigenvectors are mutually orthogonal.

Trace and Determinant Invariants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For any :math:`n \times n` matrix, the eigenvalues relate directly to the trace and determinant:

.. math::

   \sum_{i=1}^n \lambda_i = \operatorname{tr}(A), \quad \prod_{i=1}^n \lambda_i = \det(A)

For the matrix above: :math:`\lambda_1 + \lambda_2 = 3 + 1 = 4 = \operatorname{tr}(A)`, and
:math:`\lambda_1 \lambda_2 = 3 \times 1 = 3 = \det(A)`.

The Cayley-Hamilton Theorem
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Cayley-Hamilton Theorem** establishes that every square matrix satisfies its own characteristic
equation. If :math:`p(\lambda) = \det(A - \lambda I) = (-1)^n \lambda^n + c_{n-1}\lambda^{n-1} + \dots + c_0 = 0`,
then:

.. math::

   p(A) = (-1)^n A^n + c_{n-1}A^{n-1} + \dots + c_0 I = 0

For the :math:`2 \times 2` matrix :math:`A` above with characteristic polynomial :math:`\lambda^2 - 4\lambda + 3 = 0`:

.. math::

   A^2 - 4A + 3I = 0

Computing Matrix Inverses via Cayley-Hamilton
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When :math:`\det(A) \ne 0`, multiply the Cayley-Hamilton identity by :math:`A^{-1}` to express the inverse
directly in terms of matrix powers:

.. math::

   A - 4I + 3A^{-1} = 0 \implies A^{-1} = \frac{4I - A}{3}

Evaluating this expression:

.. math::

   A^{-1} = \frac{1}{3}\left( 4\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} - \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \right)
   = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 2/3 & -1/3 \\ -1/3 & 2/3 \end{bmatrix}

This provides a direct method to compute inverses and high powers :math:`A^k` without manual
matrix multiplication.

Matrix Diagonalization and Quadratic Forms
------------------------------------------

Diagonalization
~~~~~~~~~~~~~~~

An :math:`n \times n` matrix :math:`A` is diagonalizable if there exists an invertible matrix :math:`P`
and a diagonal matrix :math:`D` such that:

.. math::

   A = P D P^{-1} \iff D = P^{-1} A P

The columns of :math:`P` are :math:`n` linearly independent eigenvectors of :math:`A`, and the diagonal
entries of :math:`D` are the corresponding eigenvalues: :math:`D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)`.

For a **real symmetric matrix** (:math:`A = A^T`), the **Spectral Theorem** guarantees that:

1. All eigenvalues of :math:`A` are real.
2. Eigenvectors corresponding to distinct eigenvalues are mutually orthogonal.
3. :math:`A` can always be orthogonally diagonalized: :math:`Q^T A Q = D`, where :math:`Q` is orthogonal (:math:`Q^{-1} = Q^T`).

Diagonalization Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider the symmetric matrix:

.. math::

   A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}

The characteristic equation is :math:`(3-\lambda)^2 - 1 = \lambda^2 - 6\lambda + 8 = 0 \implies \lambda = 4, 2`.
The normalized eigenvectors are:

.. math::

   u_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \quad
   u_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}

Constructing the orthogonal modal matrix :math:`Q`:

.. math::

   Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \implies
   Q^T A Q = \begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix} = D

Quadratic Forms and Definiteness
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **quadratic form** is a homogeneous polynomial of degree two in :math:`n` variables, expressed compactly
as:

.. math::

   q(x) = x^T A x = \sum_{i=1}^n \sum_{j=1}^n a_{ij} x_i x_j

For :math:`A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}` and :math:`x = \begin{bmatrix} x \\ y \end{bmatrix}`:

.. math::

   q(x, y) = \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}
   = 3x^2 + 2xy + 3y^2

By introducing the orthogonal coordinate rotation :math:`x = Q u` where :math:`u = \begin{bmatrix} u_1 \\ u_2 \end{bmatrix}`:

.. math::

   u_1 = \frac{x + y}{\sqrt{2}}, \quad u_2 = \frac{x - y}{\sqrt{2}}

The quadratic form transforms into its **canonical principal axis representation**:

.. math::

   q(u) = u^T (Q^T A Q) u = u^T D u = 4u_1^2 + 2u_2^2

Because both eigenvalues are strictly positive, :math:`q(u_1, u_2) > 0` for all :math:`(u_1, u_2) \ne (0, 0)`.

Classification Criteria
~~~~~~~~~~~~~~~~~~~~~~~

The geometric nature of the quadric surface :math:`q(x) = c` is classified entirely by the signs of
its eigenvalues:

.. list-table:: Quadratic Form Definiteness Classifications
   :header-rows: 1
   :widths: 22 24 24 30

   * - Definiteness Class
     - Eigenvalue Condition
     - Value Behavior
     - Geometric Geometry
   * - **Positive Definite**
     - All :math:`\lambda_i > 0`
     - :math:`q(x) > 0` for all :math:`x \ne 0`
     - Elliptic paraboloid / bowl with strict minimum at origin
   * - **Positive Semidefinite**
     - All :math:`\lambda_i \ge 0`
     - :math:`q(x) \ge 0` for all :math:`x`
     - Trough / valley along zero-eigenvalue eigenvector axes
   * - **Negative Definite**
     - All :math:`\lambda_i < 0`
     - :math:`q(x) < 0` for all :math:`x \ne 0`
     - Inverted dome with strict maximum at origin
   * - **Negative Semidefinite**
     - All :math:`\lambda_i \le 0`
     - :math:`q(x) \le 0` for all :math:`x`
     - Inverted trough along zero-eigenvalue axes
   * - **Indefinite**
     - Mixed positive & negative :math:`\lambda_i`
     - Assumes both positive and negative values
     - Hyperbolic paraboloid / saddle surface
   * - **Degenerate**
     - At least one :math:`\lambda_i = 0`
     - :math:`\det(A) = 0`
     - Singular form with unconstrained directions

Eigenvalue Operations, Minimal Polynomial, and Jordan Normal Form
-----------------------------------------------------------------

Eigenvalue Transformation Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For an :math:`n \times n` matrix :math:`A` with eigenvalues :math:`\lambda_1, \dots, \lambda_n`:

- **Scalar Scaling (:math:`kA`)**: Eigenvalues are :math:`k\lambda_i`.
- **Transpose (:math:`A^T`)**: Shares the exact same eigenvalues :math:`\lambda_i` as :math:`A`.
- **Matrix Inverse (:math:`A^{-1}`)**: When :math:`\det(A) \ne 0`, eigenvalues are :math:`1/\lambda_i`.
- **Matrix Powers (:math:`A^m`)**: Eigenvalues are :math:`\lambda_i^m` with the same eigenvectors.

Minimal Polynomial
~~~~~~~~~~~~~~~~~~

The **minimal polynomial** :math:`m(\lambda)` of a square matrix :math:`A` is the unique monic polynomial
of least degree such that :math:`m(A) = 0`. By the Cayley-Hamilton theorem, :math:`m(\lambda)` always
divides the characteristic polynomial :math:`p(\lambda)`. A matrix :math:`A` is diagonalizable over
:math:`\mathbb{C}` if and only if its minimal polynomial has no repeated roots.

Jordan Normal Form
~~~~~~~~~~~~~~~~~~

.. figure:: assets/jordan-normal-form-and-blocks.svg
   :alt: Jordan Normal Form block diagonal decomposition using Jordan blocks J_k(lambda) when geometric multiplicity is smaller than algebraic multiplicity.
   :align: center
   :width: 100%
   :class: topic-infographic

   Jordan Normal Form: bridging defective matrices to block-diagonal canonical form via Jordan blocks.

Not every square matrix is diagonalizable. When the **geometric multiplicity**
(:math:`\operatorname{g.m.} = \dim \ker(A - \lambda I)`) of an eigenvalue :math:`\lambda` is strictly
less than its **algebraic multiplicity** (:math:`\operatorname{a.m.}`), :math:`A` lacks a full basis
of eigenvectors. However, every complex square matrix :math:`A` is similar to a block-diagonal
**Jordan Normal Form (JNF)** matrix :math:`J` via an invertible generalized-eigenvector matrix :math:`P`:

.. math::

   A = P J P^{-1}, \quad J = \bigoplus_{i} J_{k_i}(\lambda_i)

Each **Jordan block** :math:`J_k(\lambda)` of order :math:`k` has :math:`\lambda` on the main diagonal,
:math:`1` on the superdiagonal, and :math:`0` elsewhere:

.. math::

   J_1(\lambda) = [\lambda], \quad
   J_2(\lambda) = \begin{bmatrix} \lambda & 1 \\ 0 & \lambda \end{bmatrix}, \quad
   J_3(\lambda) = \begin{bmatrix} \lambda & 1 & 0 \\ 0 & \lambda & 1 \\ 0 & 0 & \lambda \end{bmatrix}

Key Structural Rules:

1. **Block Count**: The number of Jordan blocks associated with eigenvalue :math:`\lambda` equals its
   geometric multiplicity :math:`\dim \ker(A - \lambda I)` (not :math:`\operatorname{a.m.} - \operatorname{g.m.}`).
2. **Block Sizes**: The sum of the orders of all Jordan blocks for :math:`\lambda` equals its algebraic
   multiplicity; individual block sizes are determined by the nullity chain
   :math:`\dim \ker(A - \lambda I)^r` for :math:`r = 1, 2, \dots`.
3. **Diagonalizability Criterion**: :math:`A` is diagonalizable if and only if every Jordan block has
   order :math:`k = 1` (:math:`\operatorname{g.m.} = \operatorname{a.m.}` for every eigenvalue).

**Example (Defective :math:`3 \times 3` Matrix)**:

Consider :math:`A = \begin{bmatrix} 4 & 1 & 0 \\ 0 & 4 & 1 \\ 0 & 0 & 4 \end{bmatrix}`.

1. **Eigenvalues**: :math:`\det(A - \lambda I) = (4 - \lambda)^3 = 0 \implies \lambda = 4` with
   :math:`\operatorname{a.m.} = 3`.
2. **Geometric Multiplicity**: :math:`A - 4I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}`
   has :math:`\operatorname{rank}(A - 4I) = 2`, so :math:`\operatorname{g.m.} = \dim \ker(A - 4I) = 3 - 2 = 1`.
3. **Jordan Structure**: Because :math:`\operatorname{g.m.} = 1`, there is exactly **1** Jordan block of
   order 3: :math:`J = J_3(4) = A`. If instead a :math:`3 \times 3` matrix with :math:`\lambda = 4`
   (:math:`\operatorname{a.m.} = 3`) had :math:`\operatorname{g.m.} = 2`, its Jordan form would split into
   two blocks: :math:`J = J_2(4) \oplus J_1(4) = \begin{bmatrix} 4 & 1 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 4 \end{bmatrix}`.

Related Topics
--------------

- For practical dynamic systems and state-space ODEs, see :doc:`differential_equations`.
- For frequency-domain operational calculus and IVP resolution, see :doc:`laplace_transforms`.
- For memory layouts and algorithm vectorization, see :doc:`../dsa/data_structures`.
- For machine learning data matrix preprocessing, see :doc:`../data_analytics/machine_learning/data_and_model_training`.
