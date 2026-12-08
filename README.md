# MATH 231 — Linear Algebra I (Queens College, Fall 2026)

## Midterm 1 study material

- [**Midterm 1 Practice #1**](exams/midterm1/MATH231_midterm_1_practice_1.pdf)
- [**Midterm 1 Practice #2**](exams/midterm1/MATH231_midterm_1_practice_2.pdf)
  — same format as Practice #1, with new questions
- [**Midterm 1 Cheat Sheet**](exams/midterm1/MATH231_midterm_1_cheat_sheet.pdf)
  — two pages: notation, vector formulas, definitions, derivatives, and complex
  numbers

Both practice exams cover the material of Homework 1 and Homework 2. Each ends
with a table listing the homework problems every question is modeled on, so you
know where to look when one gives you trouble. They are practice, not a
statement about the format, the length, or the questions of the actual midterm.

Midterm 1 covers the material through **Thursday, October 1** — see
*Covered in class so far* below.

## Homework out now

- [**Homework 5 — Systems, Determinants, QR, Derivatives and Eigenvalues**](homework/MATH231_homework_5.pdf)
  — due **Sunday, December 20, 2026, 11:59 PM**. Please try to finish it before
  the final exam on Thursday, December 17.
- [**Homework 4 — Transformations, Determinants, Systems and Least Squares**](homework/MATH231_homework_4.pdf)
  — due **Sunday, November 29, 2026, 11:59 PM**
- [**Homework 3 — Matrices and Matrix Multiplication**](homework/MATH231_homework_3.pdf)
  — due **Sunday, November 8, 2026, 11:59 PM**
- [**Homework 2 — Norms, Bases, $\mathbb{R}^n$, and the Gradient**](homework/MATH231_homework_2.pdf)
  — due date to be announced on the class Discord
- [**Extra Credit 1 — NumPy for Homework 2**](homework/MATH231_extra_credit_1.pdf)
  — optional; the programming companion to Homework 2. Due date and value to be
  announced on the class Discord
- [**Homework 1 — Vectors and Complex Numbers**](homework/MATH231_homework_1.pdf)
  — due **Sunday, September 27, 2026, 11:59 PM**

> **Homework 1 is not final yet.** It will be updated again later this week with
> the final set of questions. Pull the latest version before you start working,
> and check once more before you submit.

## Covered in class so far

Section ranges are **inclusive** at both ends. A section appearing on two
consecutive dates was started in the first meeting and finished in the second.
A range that ends at a subsection (§11.1, say) stopped partway through that
section.

| Date | Lecture | Sections | What that was |
|---|---|---|---|
| Tue, Sep 1 | [Vector Unit, Part 1](lectures/vector-unit/MATH231_vectors_1_definition_and_arithmetic.pdf) | §1–§7 | magnitude and direction; the Euclidean norm; the derivative as a vector quantity; vector vs. scalar quantities; one-dimensional vectors; notation, $\mathbb{R}^2$, and signatures; addition and subtraction |
| Thu, Sep 3 | [Vector Unit, Part 1](lectures/vector-unit/MATH231_vectors_1_definition_and_arithmetic.pdf) | §7–§9 | addition and subtraction, the parallelogram rule and the triangle inequality; scalar multiplication, mirroring, and the eight algebraic laws; equality of vectors |
| Thu, Sep 3 | [Complex Numbers](lectures/vector-unit/MATH231_complex_numbers.pdf) | §1–§3 | where the real numbers run out; the imaginary unit and $a+bi$; the complex plane |
| Tue, Sep 8 | [Complex Numbers](lectures/vector-unit/MATH231_complex_numbers.pdf) | §4–§5.1 | arithmetic: addition, subtraction, multiplication, and division; the modulus |
| Tue, Sep 8 | [Vector Unit, Part 2](lectures/vector-unit/MATH231_vectors_2_dot_product_and_projection.pdf) | §10–§11.1 | relative orientation: parallel, orthogonal, and the angle between; review of the law of cosines. Stopped just before §11.2, where the law of cosines is applied to $\mathbf{u}-\mathbf{v}$ to derive the dot product formula |
| Thu, Sep 10 | [Vector Unit, Part 2](lectures/vector-unit/MATH231_vectors_2_dot_product_and_projection.pdf) | §11.2–§12 | the law of cosines applied to $\mathbf{u}-\mathbf{v}$; the dot product and cosine similarity; the orthogonality test and the algebraic laws of the dot product; unit vectors, projection, and the orthogonal piece. Finishes Part 2 |
| Tue, Sep 15 | [Vector Unit, Part 3](lectures/vector-unit/MATH231_vectors_3_norms_and_metrics.pdf) | §13–§15 | the Cauchy–Schwarz inequality; metrics, and the family of norms: Euclidean, Manhattan, Chebyshev, the $p$-norm, and unit balls; what makes a norm a norm. All of Part 3 |
| Thu, Sep 17 | [Vector Calculus Unit, Part 1](lectures/vector-calc-unit/MATH231_veccalc_1_derivatives_and_the_gradient.pdf) | §1–§7 | the derivative in one variable and its rules; the exponential and the logarithm; functions of two variables; partial derivatives; the gradient. §8 onward comes later |
| Tue, Sep 22 | [Vector Calculus Unit, Part 1](lectures/vector-calc-unit/MATH231_veccalc_1_derivatives_and_the_gradient.pdf) | §4.2–§4.3 | the derivative of the exponential function, derived two ways: by implicit differentiation, and from the definition of the derivative |
| Tue, Sep 22 | [Vector Unit, Part 4](lectures/vector-unit/MATH231_vectors_4_basis_and_span.pdf) | §16–§18.4 | the standard basis of $\mathbb{R}^2$; linear combinations, span, and basis; coordinates; dimension; other bases, and pairs that fail to span; ending on the definition of linear independence and dependence |
| Thu, Sep 24 | [Vector Unit, Part 4](lectures/vector-unit/MATH231_vectors_4_basis_and_span.pdf) | §18.4–§20 | independent vectors span the plane; what a dependent pair is a basis for; subspaces; stepping up to $\mathbb{R}^3$. Finishes Part 4 |
| Thu, Sep 24 | [Vector Unit, Part 5](lectures/vector-unit/MATH231_vectors_5_orthogonality_and_subspaces.pdf) | §21–§24.2 | orthogonal nonzero vectors are linearly independent, first in $\mathbb{R}^2$ and then in $\mathbb{R}^3$; the Pythagorean identity, proved; the standard basis in three dimensions; $\mathbb{R}^n$ and its standard basis, with every definition restated in $n$ dimensions (formulas stated, not derived) |
| Tue, Sep 29 | [Vector Unit, Part 5](lectures/vector-unit/MATH231_vectors_5_orthogonality_and_subspaces.pdf) | §24.2–§24.4 | computations with vectors in $\mathbb{R}^n$; the axioms of a vector space (the eight laws of Part 1, §8.4), which hold in $\mathbb{R}^n$ unchanged; every definition restated in $n$ dimensions |
| Thu, Oct 1 | [Vector Unit, Part 5](lectures/vector-unit/MATH231_vectors_5_orthogonality_and_subspaces.pdf) | §24.5 | what is lost in $n$ dimensions, and what is not. Finishes Part 5 and the vector unit |
| Thu, Oct 1 | Review of the vector unit: [Part 4](lectures/vector-unit/MATH231_vectors_4_basis_and_span.pdf) and [Part 5](lectures/vector-unit/MATH231_vectors_5_orthogonality_and_subspaces.pdf) | Part 4 §16–§18; Part 5 §21.6, §24.1 | basis, and linear independence and dependence, and how they relate to solving linear systems; the possible outcomes when solving a linear system, read through $2\times2$ systems as the equations of two lines in the plane: one solution (the lines cross), no solution (they are parallel), or infinitely many (they are the same line); the standard basis of $\mathbb{R}^n$; $n$ mutually orthogonal nonzero vectors span $\mathbb{R}^n$, and against them a linear system is easy to solve, since every point is the sum of its projections onto the orthogonal vectors. **Marks the cutoff for Midterm 1** |
| Tue, Oct 6 | [Matrix Unit, Part 1](lectures/matrix-unit/MATH231_matrices_1_linear_systems_and_matrix_notation.pdf) | §3–§5, §8.2 | starts the matrix unit: a matrix as a rectangular grid of numbers; reading an entry $a_{ij}$ by its row and column; the dimensions $m\times n$, rows by columns; matrix structures: diagonal, lower and upper triangular, sparse and dense; adding and subtracting matrices, entry by entry, which needs the two to have the same shape; reading a matrix as a stack of row vectors or as a row of column vectors; ending on the requirement for matrix multiplication: the number of columns of the first matrix must equal the number of rows of the second |
| Thu, Oct 8 | [Matrix Unit, Part 1](lectures/matrix-unit/MATH231_matrices_1_linear_systems_and_matrix_notation.pdf) | §2.3, §2.5, §4.2, §6.1–§6.3, §7, §8.1–§8.3, §8.5, §9.1 | matrix multiplication across different sizes, $(m\times p)(p\times n)\to m\times n$; matrix–vector products; the trace of a square matrix, the sum of its diagonal entries; the transpose of a matrix and of a vector; the squared 2-norm as $\mathbf{v}^\top\mathbf{v}$; inner and outer products, $\mathbf{u}^\top\mathbf{v}$ and $\mathbf{u}\mathbf{v}^\top$; the main diagonal of a general matrix, and how many entries it has ($\min(m,n)$ for an $m\times n$ matrix); the matrix–vector product read two ways: as the dot product of each row of the matrix with the vector, or as a linear combination of the columns of the matrix |
| Tue, Oct 13 | — | — | *No class*: the College followed a Monday schedule |
| Thu, Oct 15 | **Midterm 1** | — | Midterm 1 was held in class |
| Tue, Oct 20 | Midterm 1 review | Questions 5, 10, 12 | Question 5 (the standard basis of $\mathbb{R}^9$), Question 10 (the gradient and the directional derivative), and Question 12 (proving that a plane through the origin is a subspace of $\mathbb{R}^3$) |
| Tue, Oct 20 | Review of the vector unit: [Part 4](lectures/vector-unit/MATH231_vectors_4_basis_and_span.pdf) | §16.3, §18.4, §19 | linear independence, span, and subspaces |
| Tue, Oct 20 | [Matrix Unit, Part 2](lectures/matrix-unit/MATH231_matrices_2_column_space_rank_and_the_determinant.pdf) and [Part 1](lectures/matrix-unit/MATH231_matrices_1_linear_systems_and_matrix_notation.pdf) | Part 2 §12; Part 1 §4.3 | a review of the rank of a matrix; the identity matrix $\mathbf{I}$, with $1$s on the main diagonal and $0$s everywhere else |
| Thu, Oct 22 | [Matrix Unit, Part 2](lectures/matrix-unit/MATH231_matrices_2_column_space_rank_and_the_determinant.pdf) | §10–§12, §13.1, §14.1–§14.2, §14.5 | back to the rank of a matrix; the column space and the row space of a matrix; the action of a rank-2 and of a rank-1 matrix on vectors in $\mathbb{R}^2$, through matrix–vector multiplication; the determinant of a matrix, and its relationship to the matrix's rank |
| Tue, Oct 27 | [Matrix Unit, Part 3](lectures/matrix-unit/MATH231_matrices_3_matrices_that_move_the_plane.pdf) | §16–§18, §19.1–§19.2 | matrices as actions on the plane, transforming vectors: shear, translation, rotation, reflection, and scaling |
| Tue, Oct 27 | [Matrix Unit, Part 2](lectures/matrix-unit/MATH231_matrices_2_column_space_rank_and_the_determinant.pdf) and [Part 4](lectures/matrix-unit/MATH231_matrices_4_area_and_rotation.pdf) | Part 2 §14.1–§14.3, §14.5; Part 4 §23.1–§23.4 | a review of the determinant of a $2\times2$ matrix; its formula derived from the area of the parallelogram spanned by the column vectors of the matrix; the relationship between the rank and the determinant of a matrix; what a nonnegative determinant says about the matrix's transformation of the plane, for $\det(\mathbf{A})>1$ (areas grow), $\det(\mathbf{A})=1$ (areas are kept), $0<\det(\mathbf{A})<1$ (areas shrink), and $\det(\mathbf{A})=0$ (the plane is flattened onto a line or a point) |
| Tue, Oct 27 | [Matrix Unit, Part 3](lectures/matrix-unit/MATH231_matrices_3_matrices_that_move_the_plane.pdf) | §20.4–§20.6 | the orthogonal matrix: a square matrix $\mathbf{Q}$ with $\mathbf{Q}^\top\mathbf{Q}=\mathbf{Q}\mathbf{Q}^\top=\mathbf{I}$, so that its column vectors are mutually orthonormal; as a consequence, multiplication by $\mathbf{Q}$ is an isometry: it preserves the lengths of vectors and the angles between them |
| Thu, Oct 29 | [Matrix Unit, Part 3](lectures/matrix-unit/MATH231_matrices_3_matrices_that_move_the_plane.pdf) and [Part 1](lectures/matrix-unit/MATH231_matrices_1_linear_systems_and_matrix_notation.pdf) | Part 3 §20.6, §21.3–§21.4; Part 1 §6.4, §8.4 | more on the orthogonal matrix; the algebraic properties of the transpose: of a sum, $(\mathbf{A}+\mathbf{B})^\top=\mathbf{A}^\top+\mathbf{B}^\top$, of a product, $(\mathbf{A}\mathbf{B})^\top=\mathbf{B}^\top\mathbf{A}^\top$, and of a scalar multiple, $(c\mathbf{A})^\top=c\mathbf{A}^\top$; what orthogonal matrices do to vectors: reflections and rotations |
| Thu, Oct 29 | [Matrix Unit, Part 4](lectures/matrix-unit/MATH231_matrices_4_area_and_rotation.pdf) | §24.1–§24.5 | the rotation matrix $\mathbf{R}_\theta$, with rows $[\cos\theta, -\sin\theta]$ and $[\sin\theta, \cos\theta]$, derived; a proof that it is orthogonal and that its determinant is $1$ |
| Thu, Oct 29 | [Matrix Unit, Part 5](lectures/matrix-unit/MATH231_matrices_5_projections_and_direct_sums.pdf) | §26.1–§26.2, §27.1–§27.2, §28.4 | the projection matrix $\mathbf{P}$, and idempotency under multiplication, $\mathbf{P}^2=\mathbf{P}$; a review of the projection of one vector onto another, and what each piece of its formula means; the matrix that projects vectors onto the line spanned by another vector (a one-dimensional subspace), derived from that formula, with a proof that it is a projection matrix; ending on a geometric construction of the orthogonal reflection matrix, which reflects vectors about the line spanned by a vector. To be continued on Tue, Nov 3 |
| Tue, Nov 3 | [Matrix Unit, Part 3](lectures/matrix-unit/MATH231_matrices_3_matrices_that_move_the_plane.pdf) and [Part 5](lectures/matrix-unit/MATH231_matrices_5_projections_and_direct_sums.pdf) | Part 3 §20.4–§20.6; Part 5 §26.2, §27.1–§27.2, §27.4, §28.4–§28.6 | a review of orthogonal matrices, with proofs of their isometry properties: multiplication by an orthogonal matrix preserves the length of a vector, and consequently the angle between a pair of vectors; the reflection matrix about the line spanned by a vector; a review of the projection matrix, and the idempotency property $\mathbf{P}^2=\mathbf{P}$ that defines one; the Householder reflector, constructed from scratch out of the building blocks already defined for reflections: the mirror passes through the vector mean (centroid) of $\mathbf{u}$ and $\lVert\mathbf{u}\rVert\,\mathbf{e}_1$, and reflecting across it sends $\mathbf{u}$ to $\lVert\mathbf{u}\rVert\,\mathbf{e}_1$; orthogonal projection matrices, with $\mathbf{P}^2=\mathbf{P}$ and $\mathbf{P}^\top=\mathbf{P}$, and how they differ from "orthogonal" matrices, with $\mathbf{Q}^\top\mathbf{Q}=\mathbf{I}$ |
| Thu, Nov 5 | [Matrix Unit, Part 5](lectures/matrix-unit/MATH231_matrices_5_projections_and_direct_sums.pdf) and [Part 6](lectures/matrix-unit/MATH231_matrices_6_null_space_and_rank_nullity.pdf) | Part 5 §27.4, §29.1–§29.5; Part 6 §31.1 | orthogonal projections: for $\mathbf{P}^2=\mathbf{P}$ and $\mathbf{P}^\top=\mathbf{P}$, the leftover $\mathbf{v}-\mathbf{P}\mathbf{v}$ is orthogonal to every vector of $\mathrm{col}[\mathbf{P}]$; the direct sum: splitting a vector into a piece on each of two subspaces, the split being unique, and the definition $V=U\oplus W$, which holds exactly when the two subspaces reach every vector of $V$ and meet only at $\mathbf{0}$; direct sums need not be orthogonal; every projection splits the space, $\mathbb{R}^n=\mathrm{col}[\mathbf{P}]\oplus\mathrm{col}[\mathbf{I}-\mathbf{P}]$; then an introduction to the null space of $\mathbf{A}\in\mathbb{R}^{m\times n}$, $\mathrm{null}[\mathbf{A}]$, the set of all $\mathbf{x}\in\mathbb{R}^n$ that $\mathbf{A}$ sends to zero, $\mathbf{A}\mathbf{x}=\mathbf{0}$ |
| Tue, Nov 10 | [Matrix Unit, Part 6](lectures/matrix-unit/MATH231_matrices_6_null_space_and_rank_nullity.pdf), [Part 2](lectures/matrix-unit/MATH231_matrices_2_column_space_rank_and_the_determinant.pdf) and [Part 3](lectures/matrix-unit/MATH231_matrices_3_matrices_that_move_the_plane.pdf) | Part 6 §31.2, §31.4, §32.1; Part 2 §13.1–§13.2; Part 3 §15–§19, §17.2–§17.3 | more on the null space: if $\mathbf{A}\in\mathbb{R}^{m\times n}$ with $m\ge n$ and $\mathrm{rank}(\mathbf{A})=n$, then $\mathrm{null}[\mathbf{A}]$ contains only the zero vector; the null space is a subspace of the input space of the function $f(\mathbf{x})=\mathbf{A}\mathbf{x}$, that is, of its domain, which led to linear functions (linear maps) and their two defining properties, additivity, $f(\mathbf{x}+\mathbf{y})=f(\mathbf{x})+f(\mathbf{y})$, and homogeneity, $f(c\mathbf{x})=c\,f(\mathbf{x})$; the sets $C^n$ and $C^\infty$, used to discuss the linearity of the derivative operator and other examples of linear operators; a function that is not linear by that definition, $f(\mathbf{x})=\mathbf{A}\mathbf{x}+\mathbf{b}$, defined as an affine function: a linear function followed by a constant shift; a review of the types of matrix actions on the plane, and the translation matrix, derived as the augmented-matrix encoding $[\mathbf{A}\mid\mathbf{b}]$ of an affine transformation; back to the null space, with pictures associating the null space with the domain and the zero vector with the range; ending on a hint of the rank–nullity theorem, a relationship between the rank of a matrix, the dimension of its null space (the nullity) and its number of columns. Linear functions on $C^n$ and $C^\infty$, the derivative operator and affine functions are not yet in the lecture notes |
| Thu, Nov 12 | [Matrix Unit, Part 6](lectures/matrix-unit/MATH231_matrices_6_null_space_and_rank_nullity.pdf) and [Part 8](lectures/matrix-unit/MATH231_matrices_8_gaussian_elimination.pdf) | Part 6 §31–§32; Part 8 §40.1, §41.1, §42.1 | more on the null space, and the rank–nullity theorem, $\mathrm{rank}(\mathbf{A})+\mathrm{nullity}(\mathbf{A})=n$ for $\mathbf{A}\in\mathbb{R}^{m\times n}$; ending on an introduction to the two phases of Gaussian elimination: (1) form the augmented matrix $\mathbf{M}=[\mathbf{A}\mid\mathbf{b}]$ and systematically reduce $\mathbf{A}$ to upper triangular form with row operations, giving $\tilde{\mathbf{M}}=[\mathbf{U}\mid\tilde{\mathbf{b}}]$ with $\mathbf{U}$ upper triangular; (2) solve $\mathbf{U}\mathbf{x}=\tilde{\mathbf{b}}$ by back substitution |
| Tue, Nov 17 | [Matrix Unit, Part 2](lectures/matrix-unit/MATH231_matrices_2_column_space_rank_and_the_determinant.pdf) and [Part 8](lectures/matrix-unit/MATH231_matrices_8_gaussian_elimination.pdf) | Part 2 §10.1, §10.3; Part 8 §40.1–§40.3, §41.1, §42.1–§42.3, §44.3 | the geometry of $\mathbf{A}\mathbf{x}=\mathbf{b}$: the columns of $\mathbf{A}$ span a subspace, the column space $\mathrm{col}[\mathbf{A}]$, and solving the system asks how to combine those columns to reach $\mathbf{b}$; for a square $\mathbf{A}\in\mathbb{R}^{n\times n}$, with $\mathbf{b},\mathbf{x}\in\mathbb{R}^n$, a decision tree for the outcome: is $\mathbf{b}\in\mathrm{col}[\mathbf{A}]$? If not, no solution exists. If so, is $\mathbf{A}$ of full rank, $\mathrm{rank}(\mathbf{A})=n$? If it is, $\mathbf{x}$ exists and is unique; if not, there are infinitely many solutions. Gaussian elimination in two phases: (1) form the augmented matrix $\mathbf{M}=[\mathbf{A}\mid\mathbf{b}]$ and reduce $\mathbf{A}$ to upper triangular form with row operations, giving $\tilde{\mathbf{M}}=[\mathbf{U}\mid\tilde{\mathbf{b}}]$; (2) solve $\mathbf{U}\mathbf{x}=\tilde{\mathbf{b}}$ by back substitution. Eliminating a variable by combining linear equations, matched step by step with introducing a zero by a row operation; the rows of $\mathbf{M}$ written $\rho_1,\rho_2,\dots$ (the notes write $R_1,R_2,\dots$). The algorithm carried out on a $3\times3$ system |

## About this course

A first-semester linear algebra course covering a broad range of foundational
topics with a strong emphasis on **computational applications and methods**. The
course pairs the theory of vector spaces, matrices, and eigenstructure with the
numerical analysis and machine-learning applications that make it useful in
practice. **Python** is the only programming language used in this course.

> This is a **tentative, wide-breadth draft** — deliberately more than one
> semester of material — from which topics are selected by interest and
> importance. Items are priority-tagged `[Core]` / `[Recommended]` /
> `[Enrichment]` so a one-semester path can be carved cleanly.

## Course information

| | |
|---|---|
| **Institution** | Queens College (CUNY) |
| **Instructor** | Kevin Bedoya |
| **Term / session** | Fall 2026 — Regular Academic Session |
| **Meeting dates** | August 28, 2026 – December 21, 2026 |
| **Days / time** | Tuesday & Thursday, 12:10 – 2:00 PM |
| **Location** | Kiely Hall, Room 326 |
| **Credits / units** | 4 credits |
| **Instruction mode** | In-person |
| **Office hours** | Thursday, 3:00 – 4:00 PM |
| **Office location** | Kiely Hall, Room 508 — the Math lounge, in Kiely Tower |
| **Requirement designation** | Required Core — Mathematical & Quantitative Reasoning |
| **Enrollment requirement** | PRE: MATH 141 or 151, minimum grade C− |

The Math lounge is a good place to work — plenty of chalkboards and other people
doing mathematics. **Please email ahead** if you plan to come to office hours, so
I know to expect you.

## Grading

| Component | Weight | Detail |
|---|---|---|
| Homework — 5 assignments | 20% | 4% each; written and distributed by the instructor |
| Projects — 2 | 15% | 7.5% each; written and distributed by the instructor |
| Midterm 1 | 20% | |
| Midterm 2 | 20% | |
| Final exam | 25% | |
| **Total** | **100%** | |

Extra credit will be discussed as the semester progresses.

## Grades

Course grades are posted on **Gradesly** — <https://gradesly.com/users/sign_in> —
the platform students use to view their MATH 231 grades. Sign-in / enrollment
instructions will be announced by the instructor at the appropriate time.

## Repository layout

Every document is kept as LaTeX source alongside its compiled PDF; the PDF is
the artifact handed to students, and the `.tex` is what gets edited. Build
artifacts (`.aux`, `.log`, `.out`, …) are gitignored.

### Official course documents

- **`syllabus/`** — the Section 10 syllabus, `231_sec10_bedoya.tex` / `.pdf`.
  The filename follows the department's required `number_section_lastname`
  format; do not rename the exported PDF. This is the authoritative document.
- **`welcome-letter/`** — the letter sent to students before the term starts:
  logistics, platforms, and the textbook and programming stance.
- **`schedule/`** — the Fall 2026 meeting-by-meeting schedule (Tue/Thu), with
  college-closure and no-class days highlighted.

### Course design

- **`course_plan/`** — two companion progression documents: *A Natural
  Progression Through the Course Material* (`MATH231_progression_2026-07-01`),
  the unit-by-unit build order, and *A Historical Progression*
  (`MATH231_history_2026-08-04`), the same material in the order it was actually
  discovered.
- **`tentative_textbooks/`** — the referenced texts with bibliographic details
  and links.
- **`plan/`** — **working material, not finalized.** The candidate project and
  demo menu and the not-guaranteed topics list. Nothing here is assigned or
  promised; see `plan/README.md`. Where this directory and an official document
  disagree, the official document wins.

### Teaching material

- **`lectures/`** — lecture notes, grouped by unit:
  - `primer/` — the pre-course foundations review
  - `vector-unit/` — vectors, dot product and projection, norms and metrics,
    basis and span, orthogonality and subspaces, complex numbers
  - `matrix-unit/` — linear systems and matrix notation
  - `computational-unit/` — operation counting, $k$-nearest neighbours,
    $k$-means clustering, Gram–Schmidt, matrix multiplication, gradient descent
  - `vector-calc-unit/` — derivatives and the gradient, $n$ dimensions and the
    Hessian
  - `python-recipe/` — `MATH231_python_recipes.md`, a running set of short
    Python recipes keyed to the lecture sections
- **`setup/`** — student setup guides: 1 · Git and GitHub, 2 · Python, pip, and
  an IDE.

### Assessments

- **`homework/`** — the 5 homework assignments, and the optional extra-credit
  assignments that accompany them
- **`projects/`** — the 2 projects
- **`exams/`** — the two midterms and the final. `exams/midterm1/` holds the
  Midterm 1 practice exams and cheat sheet
- **`demos/`** — in-lecture computational demos

Projects and demos are placeholders so far — those directories exist but the
material is written and distributed as the semester progresses. Assignments and
study material that have been distributed are linked at the top of this README.

## Reference texts

- Boyd & Vandenberghe, *Introduction to Applied Linear Algebra* — applied spine
- Trefethen & Bau, *Numerical Linear Algebra* — numerical methods
- Strang, *Linear Algebra and Its Applications* — subspaces & intuition
- Axler, *Linear Algebra Done Right* — theoretical foundation
