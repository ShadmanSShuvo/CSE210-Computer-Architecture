SEC8_FORMULAS = r"""
\section{Formula \& Rules Sheet}

\subsection{Two's Complement \& Digital Arithmetic Formulas}
\begin{formulabox}[Fundamental Arithmetic Equations]
\begin{itemize}
  \item \textbf{Signed 2's Complement Value:}
    \[
    X = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i
    \]
  \item \textbf{Signed Range ($n$ bits):}
    \[
    [-2^{n-1}, \; 2^{n-1} - 1] \quad (\text{For } n=4: [-8, +7]; \quad n=8: [-128, +127]; \quad n=32: [-2^{31}, 2^{31}-1])
    \]
  \item \textbf{Unsigned Range ($n$ bits):}
    \[
    [0, \; 2^n - 1] \quad (\text{For } n=4: [0, 15]; \quad n=8: [0, 255])
    \]
  \item \textbf{Two's Complement Negation:}
    \[
    -X = \overline{X} + 1
    \]
  \item \textbf{Full Adder Equations:}
    \[
    \text{Sum}_i = A_i \oplus B_i \oplus C_i, \qquad C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)
    \]
  \item \textbf{Signed Overflow from Carry Bits:}
    \[
    V = C_{n-1} \oplus C_n = C_{in\_msb} \oplus C_{out\_msb}
    \]
  \item \textbf{Signed Addition Overflow from Operands \& Sum:}
    \[
    V = (A_{n-1} \cdot B_{n-1} \cdot \overline{S_{n-1}}) + (\overline{A_{n-1}} \cdot \overline{B_{n-1}} \cdot S_{n-1})
    \]
  \item \textbf{Signed Subtraction Overflow ($A - B$):}
    \[
    V = (A_{n-1} \cdot \overline{B_{n-1}} \cdot \overline{S_{n-1}}) + (\overline{A_{n-1}} \cdot B_{n-1} \cdot S_{n-1})
    \]
  \item \textbf{Zero Flag:}
    \[
    Z = \overline{S_{n-1} + S_{n-2} + \dots + S_0} = \prod_{i=0}^{n-1} \overline{S_i}
    \]
\end{itemize}
\end{formulabox}

\subsection{Floating-Point Representation \& Pipeline Formulas}
\begin{formulabox}[FP16 Hardware Equations]
\begin{itemize}
  \item \textbf{Biased Exponent to Actual Exponent (Bias = 15):}
    \[
    E_{\text{actual}} = E - 15, \qquad E = E_{\text{actual}} + 15
    \]
  \item \textbf{FP16 Value Equation:}
    \[
    V = (-1)^S \times \left(1 + \sum_{i=1}^{10} F_{10-i} 2^{-i}\right) \times 2^{E - 15}
    \]
  \item \textbf{Alignment Shift Amount:}
    \[
    \Delta E = |E_A - E_B|
    \]
  \item \textbf{Sticky Bit Definition:}
    \[
    \text{Sticky} = \bigvee \text{all bits discarded past Round bit}
    \]
  \item \textbf{Round to Nearest, Ties to Even (RNE):}
    \[
    \text{Round\_Up} = G \cdot (R + S + \text{LSB})
    \]
  \item \textbf{Exponent Exception Bounds:}
    \[
    \text{Overflow Asserted if: } E \ge 31, \qquad \text{Underflow Asserted if: } E \le 0
    \]
\end{itemize}
\end{formulabox}

\subsection{MIPS Processor Architecture Formulas}
\begin{formulabox}[MIPS Control \& Addressing Equations]
\begin{itemize}
  \item \textbf{Custom 4-Bit MIPS Branch Target Address (Word-Addressed):}
    \[
    PC_{\text{target}} = (PC + 1) + \text{SignExt}(\text{offset}) \quad (\text{Offset } \in [-8, +7])
    \]
  \item \textbf{Custom 4-Bit MIPS Branch Offset Calculation:}
    \[
    \text{Offset} = \text{Target\_Address} - (PC + 1)
    \]
  \item \textbf{Custom 4-Bit MIPS Memory Effective Address:}
    \[
    \text{EffectiveAddress} = \text{ZeroExt}(R[\text{base}]) + \text{SignExt}(\text{offset})
    \]
  \item \textbf{Standard 32-Bit MIPS Branch Target Address (Byte-Addressed):}
    \[
    PC_{\text{target}} = (PC + 4) + (\text{SignExt}(\text{offset}) \ll 2)
    \]
  \item \textbf{Standard 32-Bit MIPS Array Byte Address:}
    \[
    \text{Address}(A[i]) = \text{Base}(A) + (i \ll 2)
    \]
  \item \textbf{Branch Decision Signal (Hardware Comparator):}
    \[
    \text{BranchTaken} = \text{Branch} \land (\text{Zero} \oplus \text{BranchNE})
    \]
\end{itemize}
\end{formulabox}
"""
