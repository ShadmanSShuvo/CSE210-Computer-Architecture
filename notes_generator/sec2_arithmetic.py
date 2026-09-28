SEC2_ARITHMETIC = r"""
\section{Number Representation \& Digital Arithmetic}

\subsection{Binary Number Systems Overview}

Digital hardware represents integers using fixed-width bit vectors. For an $n$-bit register:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l c c c p{4.5cm}}
\toprule
\textbf{Representation} & \textbf{Range ($n=4$)} & \textbf{Formula for Value} & \textbf{Zeroes} & \textbf{Hardware Consequence} \\
\midrule
\textbf{Unsigned} & $[0, 15]$ & $\sum_{i=0}^{n-1} b_i 2^i$ & One (\texttt{0000}) & Pure magnitude addition; carry-out indicates overflow. \\
\textbf{Sign-Magnitude} & $[-7, +7]$ & $(-1)^{b_{n-1}} \sum_{i=0}^{n-2} b_i 2^i$ & Two (\texttt{0000}, \texttt{1000}) & Requires separate sign and magnitude adder/subtractor logic. \\
\textbf{1's Complement} & $[-7, +7]$ & $-b_{n-1}(2^{n-1}-1) + \sum_{i=0}^{n-2} b_i 2^i$ & Two (\texttt{0000}, \texttt{1111}) & End-around carry required during addition; complex. \\
\textbf{2's Complement} & $[-8, +7]$ & $-b_{n-1}2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$ & \textbf{One (\texttt{0000})} & \textbf{Identical adder hardware for addition and subtraction!} \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Two's Complement Mechanics \& Properties}

Two's complement is the universal standard in modern processors (including the 4-bit MIPS and 32-bit MIPS studied in this course).

\begin{formulabox}[Two's Complement Range \& Evaluation]
For an $n$-bit two's complement integer:
\[
\text{Range} = [-2^{n-1}, \; 2^{n-1} - 1]
\]
\begin{itemize}
  \item \textbf{4-bit:} $[-2^3, 2^3 - 1] = [-8, +7]$ \quad (used in Assignment 1 and Assignment 3 ALU/Registers)
  \item \textbf{8-bit:} $[-2^7, 2^7 - 1] = [-128, +127]$ \quad (used in MIPS memory address offset/byte calculations)
  \item \textbf{16-bit:} $[-2^{15}, 2^{15} - 1] = [-32768, +32767]$ \quad (used in standard MIPS immediate fields)
  \item \textbf{32-bit:} $[-2^{31}, 2^{31} - 1] = [-2147483648, +2147483647]$ \quad (used in MIPS Online)
\end{itemize}
\textbf{Asymmetry Property:} There is always \textbf{one more negative number} than positive numbers because $0$ belongs to the non-negative set. For 4 bits, $-8$ (\texttt{1000}) exists, but $+8$ does not! Negating $-8$ causes signed overflow!
\end{formulabox}

\subsubsection{Two's Complement Negation}
To negate an integer $X$:
\[
-X = \overline{X} + 1
\]
\textbf{Hardware implementation:} Invert each bit using NOT/XOR gates and assert the carry-in ($C_{in} = 1$) of the adder:
\[
A - B = A + \overline{B} + 1
\]

\subsubsection{Sign Extension}
When expanding an $m$-bit signed number into an $n$-bit field ($n > m$), replicate the most significant bit (MSB) into all higher bit positions:
\[
\text{SignExt}(X) = \{\underbrace{X_{m-1}, X_{m-1}, \dots, X_{m-1}}_{n-m \text{ times}}, X_{m-1}, \dots, X_0\}
\]
\textbf{Mathematical Proof:}
\[
-2^{m-1} = -2^{n-1} + 2^{n-2} + \dots + 2^{m-1}
\]
Hence the numerical value is strictly preserved. In Assignment 3, 4-bit immediate values in branch and memory instructions are sign-extended to 8 bits for effective address addition.

\subsection{Signed Overflow vs. Carry-Out: The Crucial Distinction}

\begin{vivabox}[Carry-Out ($C$) vs. Signed Overflow ($V$)]
Understanding the difference between Carry and Overflow was a high-frequency question in the lab viva:
\begin{itemize}
  \item \textbf{Carry-Out ($C$):} Indicates that an \textbf{unsigned} arithmetic operation produced a result exceeding the representable $n$-bit unsigned range $[0, 2^n - 1]$. It is simply the carry generated out of the MSB slice ($C_{out} = C_n$).
  \item \textbf{Signed Overflow ($V$):} Indicates that a \textbf{signed} 2's complement operation produced a result outside the valid signed range $[-2^{n-1}, 2^{n-1} - 1]$. The sign bit of the result is mathematically incorrect!
\end{itemize}
\end{vivabox}

\begin{formulabox}[Signed Overflow Detection Rules]
\textbf{Rule 1 (From Carry Bits):} Overflow occurs if and only if the carry into the sign bit differs from the carry out of the sign bit:
\[
V = C_{in\_msb} \oplus C_{out\_msb} = C_{n-1} \oplus C_n
\]
For a 4-bit adder: $V = C_3 \oplus C_4$.

\textbf{Rule 2 (From Operand Signs \& Result Sign):} Overflow can only occur when adding two operands of the \textbf{same sign} and obtaining a result of the \textbf{opposite sign}:
\begin{itemize}
  \item Positive $+$ Positive $=$ Negative $\implies V = 1$
  \item Negative $+$ Negative $=$ Positive $\implies V = 1$
  \item Positive $+$ Negative $\implies$ \textbf{Never overflows!}
\end{itemize}
Expressed as a boolean equation (where $A_{n-1}, B_{n-1}$ are operand MSBs and $S_{n-1}$ is sum MSB):
\[
V = (A_{n-1} \cdot B_{n-1} \cdot \overline{S_{n-1}}) + (\overline{A_{n-1}} \cdot \overline{B_{n-1}} \cdot S_{n-1})
\]
\textbf{For Subtraction ($A - B$):} Subtraction is $A + (-B)$. Overflow occurs if:
\[
V = (A_{n-1} \cdot \overline{B_{n-1}} \cdot \overline{S_{n-1}}) + (\overline{A_{n-1}} \cdot B_{n-1} \cdot S_{n-1})
\]
\end{formulabox}

\begin{examplebox}[4-Bit Overflow Tracing]
\textbf{Case 1: Addition with Overflow ($(+5) + (+4)$):}
\begin{itemize}
  \item $A = +5 = \bin{0101}$, $B = +4 = \bin{0100}$, $C_{in} = 0$.
  \item Bit addition:
    \begin{itemize}
      \item Bit 0: $1 + 0 + 0 = 1, C_1 = 0$
      \item Bit 1: $0 + 0 + 0 = 0, C_2 = 0$
      \item Bit 2: $1 + 1 + 0 = 0, C_3 = 1$
      \item Bit 3 (MSB): $0 + 0 + 1 = 1, C_4 = 0$
    \end{itemize}
  \item Result: $S = \bin{1001}$ (which represents $-7$ in 2's complement).
  \item Flags:
    \begin{itemize}
      \item $C = C_4 = 0$ (no unsigned carry out).
      \item $S = S_3 = 1$ (negative result).
      \item $V = C_3 \oplus C_4 = 1 \oplus 0 = 1$ \textbf{(Signed Overflow asserted!)}
      \item Alternatively: $A_3=0, B_3=0, S_3=1 \implies \overline{0} \cdot \overline{0} \cdot 1 = 1$.
      \item $Z = 0$ (result is non-zero).
    \end{itemize}
\end{itemize}

\textbf{Case 2: Addition with Carry but NO Overflow ($(-3) + (+5)$):}
\begin{itemize}
  \item $A = -3 = \bin{1101}$, $B = +5 = \bin{0101}$, $C_{in} = 0$.
  \item Bit addition:
    \begin{itemize}
      \item Bit 0: $1 + 1 + 0 = 0, C_1 = 1$
      \item Bit 1: $0 + 0 + 1 = 1, C_2 = 0$
      \item Bit 2: $1 + 1 + 0 = 0, C_3 = 1$
      \item Bit 3 (MSB): $1 + 0 + 1 = 0, C_4 = 1$
    \end{itemize}
  \item Result: $S = \bin{0010} = +2$ (mathematically correct!).
  \item Flags:
    \begin{itemize}
      \item $C = C_4 = 1$ (unsigned carry occurred).
      \item $S = S_3 = 0$ (positive result).
      \item $V = C_3 \oplus C_4 = 1 \oplus 1 = 0$ \textbf{(NO signed overflow!)}
      \item $Z = 0$.
    \end{itemize}
\end{itemize}
\end{examplebox}

\begin{quiztrapbox}[Carry Does Not Mean Overflow!]
\begin{itemize}
  \item \textbf{Common error:} Assuming that $C = 1$ implies an overflow error. In signed arithmetic, carry-out happens all the time on valid positive results (as in $(-3) + (+5) = +2$, where $C=1$ but $V=0$).
  \item \textbf{MIPS branch/overflow trap:} In MIPS, \inst{add} and \inst{addi} generate a hardware exception on signed overflow ($V=1$). Instructions \inst{addu} and \inst{addiu} still perform identical binary addition, but \textbf{ignore the overflow flag}.
  \item \textbf{Carry in logical operations:} In standard ALUs (including \texttt{ALU.circ}), logical operations (AND, OR, XOR) \textbf{force $C = 0$ and $V = 0$} because carry and overflow are undefined for bitwise logic!
\end{itemize}
\end{quiztrapbox}
"""
