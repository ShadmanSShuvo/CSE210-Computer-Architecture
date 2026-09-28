SEC11_REVISION_PLANS = r"""
\section{Last-Minute Rapid Revision Strategies}

\subsection{30-Minute Targeted Revision Plan}

If you have exactly 30 minutes before entering the exam hall, follow this prioritized timetable:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{c p{4.2cm} p{8cm}}
\toprule
\textbf{Time} & \textbf{Core Focus Area} & \textbf{Exact Topics to Review \& Verify} \\
\midrule
\textbf{00--07 min} & \textbf{ALU \& Status Flags} & Review $C$ vs. $V$ distinction ($V = C_3 \oplus C_4$). Memorize conditioning equation $Y_i = \overline{cs_1} B_i + \overline{cs_2} cs_1 + cs_2 cs_1 \overline{B_i}$. Note that $C=0, V=0$ in logical mode. \\
\textbf{08--15 min} & \textbf{Floating Point (FPA)} & Practice one decimal $\to$ FP16 conversion (bias = 15). Review the 3 pipeline stages. Memorize RNE rounding formula: $\text{Round\_Up} = G \cdot (R + S + \text{LSB})$. Review Test Case 2 (carry normalization) and Test Case 5 (underflow cancellation). \\
\textbf{16--23 min} & \textbf{4-Bit MIPS Datapath \& Control} & Memorize instruction formats (R, S, I, J). Review the 10 control signals for \inst{add}, \inst{subi}, \inst{beq}, \inst{bneq}, \inst{lw}, \inst{sw}. Remember branch offset is relative to $PC+1$ and is NOT shifted by 2! Review hardware \inst{push}/\inst{pop}. \\
\textbf{24--30 min} & \textbf{MIPS Online \& Recursion} & Review stack frame allocation (\inst{addi \$sp, \$sp, -24}). Verify saving \reg{\$ra} and arguments \reg{\$a0--\$a3}. Review array addressing: \inst{sll \$t0, \$i, 2} followed by \inst{add \$t0, \$base, \$t0}. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{10-Minute Ultra-Quick Review: Highest-Value Facts}

\begin{formulabox}[10-Minute Survival Summary]
\begin{itemize}
  \item \textbf{Signed Overflow:} $V = C_{in\_msb} \oplus C_{out\_msb}$. Only possible when adding same-sign operands or subtracting opposite-sign operands!
  \item \textbf{ALU Mode Table:}
    \begin{itemize}
      \item \texttt{000}: Add with carry ($A + B + 1$, $C_{in}=1$)
      \item \texttt{011}: Decrement $A$ ($A - 1$, $Y=\texttt{1111}$, $C_{in}=0$)
      \item \texttt{100}: Add ($A + B$, $C_{in}=0$)
      \item \texttt{111}: Subtract with borrow ($A - B - 1$, $Y=\overline{B}$, $C_{in}=0$)
      \item \texttt{X01}: Bitwise XOR ($C=0, V=0$)
      \item \texttt{X10}: Bitwise OR ($C=0, V=0$)
    \end{itemize}
  \item \textbf{FP16 Fields:} 1 Sign, 5 Exponent (Bias = 15), 10 Fraction (implicit 1.).
  \item \textbf{FP16 Rounding:} Round up if $G \land (R \lor S \lor \text{Bit 2})$.
  \item \textbf{FP16 Flags:} Overflow if $E \ge 31$; Underflow if $E \le 0$.
  \item \textbf{4-Bit MIPS Branch Offset:} $\text{Offset} = \text{Target} - (PC + 1) \in [-8, +7]$. \textbf{NO shift by 2!}
  \item \textbf{4-Bit MIPS Hardware Stack:} \inst{push \$reg} writes $\text{Mem}[SP]$ and decrements $SP$; \inst{pop \$reg} increments $SP$ and reads $\text{Mem}[SP]$.
  \item \textbf{Far Branch Rule:} \texttt{beq} outside $[-8, +7]$ expands to: \texttt{bneq \$rs, \$rt, +1} followed by \texttt{j Target}.
  \item \textbf{MIPS Online Recursion:} Always save \reg{\$ra} before issuing \inst{jal}!
\end{itemize}
\end{formulabox}

\subsection{Things I Must Be Able to Do on Tomorrow's Quiz}

\begin{enumerate}
  \item \textbf{ALU Flag Evaluation:} Given $A, B$, and control signals, calculate the 4-bit output $S[3:0]$ and status flags $C, S, V, Z$.
  \item \textbf{ALU Circuit Reverse-Engineering:} Given outputs and flags, identify which operation was performed and determine $cs_2, cs_1, cs_0$.
  \item \textbf{FP16 Conversion:} Convert any decimal fraction (e.g., $+12.5$ or $-6.75$) into 16-bit hex and vice-versa.
  \item \textbf{FP16 Addition Trace:} Align exponents by shifting the smaller significand, compute $G, R, S$, perform 14-bit arithmetic, normalize, and apply RNE rounding.
  \item \textbf{MIPS Instruction Encoding:} Given an assembly instruction (R, S, I, or J), compute its 16-bit binary and 4-digit hexadecimal machine code.
  \item \textbf{MIPS Instruction Decoding:} Given a 4-digit hex word, extract Opcode, source/dest registers, and immediate/offset, and write the assembly statement.
  \item \textbf{MIPS Control Bit Derivation:} Fill in the 10 control signals for any supported instruction directly from datapath reasoning.
  \item \textbf{Branch Offset Calculation:} Compute the exact 4-bit 2's complement offset for any branch instruction from current $PC$ and label address.
  \item \textbf{Recursive Assembly Translation:} Write a complete 32-bit MIPS subroutine with proper stack frame allocation, preserving \reg{\$ra} and arguments.
\end{enumerate}
"""
