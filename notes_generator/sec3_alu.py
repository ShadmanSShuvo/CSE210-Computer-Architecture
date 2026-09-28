SEC3_ALU = r"""
\section{Assignment 1 — IC-Level 4-Bit ALU Design}

\subsection{Design Constraints \& Architectural Partitioning}

The primary objective of Assignment 1 was the synthesis of a 4-bit Arithmetic Logic Unit under strict physical IC-level constraints:
\begin{itemize}
  \item \textbf{No high-level simulation primitives:} The design must be realized using real Transistor-Transistor Logic (TTL) 74xx-series integrated circuits.
  \item \textbf{Strict SSI/MSI Partitioning:}
    \begin{itemize}
      \item The parallel arithmetic core is a single \textbf{74283 4-bit binary full adder with fast lookahead carry}.
      \item The input conditioning circuit that transforms operand $B$ into vector $Y$ and computes carry-in $C_{in}$ must be constructed \textbf{entirely from SSI gates} (7404 NOT, 7408 AND, 7432 OR, 7486 XOR).
      \item Operation selection and bus multiplexing use \textbf{74157 Quad 2-to-1 data selectors}.
    \end{itemize}
  \item \textbf{Status Register Generation:} Status flags ($C, S, V, Z$) must be derived combinationally and conditioned so that carry and overflow are asserted \textbf{only during arithmetic operations}.
\end{itemize}

\subsection{Functional Specifications \& Operation Mode Table}

The ALU receives two 4-bit operands $A[3:0], B[3:0]$ and a 3-bit control code $cs_2, cs_1, cs_0$. The assigned operations correspond to \textbf{Section A1, Group 1} of the course specification:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{c c c l l c c p{3.2cm}}
\toprule
$cs_2$ & $cs_1$ & $cs_0$ & \textbf{Class} & \textbf{Function Performed} & $C_{in}$ & $Y[3:0]$ & \textbf{Hardware Execution Path} \\
\midrule
\texttt{0} & \texttt{0} & \texttt{0} & Arithmetic & \textbf{Add with Carry} ($A + B + 1$) & \texttt{1} & $B$ & 74283 Adder \\
\texttt{0} & \texttt{1} & \texttt{1} & Arithmetic & \textbf{Decrement $A$} ($A - 1$) & \texttt{0} & \texttt{1111} ($-1$) & 74283 Adder \\
\texttt{1} & \texttt{0} & \texttt{0} & Arithmetic & \textbf{Add} ($A + B$) & \texttt{0} & $B$ & 74283 Adder \\
\texttt{1} & \texttt{1} & \texttt{1} & Arithmetic & \textbf{Subtract with Borrow} ($A - B - 1$) & \texttt{0} & $\overline{B}$ & 74283 Adder \\
\texttt{X} & \texttt{0} & \texttt{1} & Logical & \textbf{Bitwise XOR} ($A \oplus B$) & \texttt{0} & -- & 7486 XOR Array $\to$ 74157 Mux \\
\texttt{X} & \texttt{1} & \texttt{0} & Logical & \textbf{Bitwise OR} ($A + B$) & \texttt{0} & -- & 7432 OR Array $\to$ 74157 Mux \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{1-Bit ALU: Build It and Derive the Flags}

\begin{vivabox}[Core Viva Topic: The 1-Bit ALU Slice]
A classic viva and quiz requirement is: \textit{``Given a set of arithmetic and logic operations, design a 1-bit ALU slice and derive the equations for the status flags.''}
\end{vivabox}

\subsubsection{1. Primitive Building Blocks}
A 1-bit ALU slice takes inputs $A_i, B_i$, a carry-in $C_i$, and operation select lines. Internally, it consists of:
\begin{enumerate}
  \item \textbf{Logic Module:}
    \begin{itemize}
      \item AND Gate: $L_0 = A_i \cdot B_i$
      \item OR Gate: $L_1 = A_i + B_i$
      \item XOR Gate: $L_2 = A_i \oplus B_i$
      \item NOT Gate: $L_3 = \overline{A_i}$
    \end{itemize}
  \item \textbf{Full Adder Cell:}
    \[
    \text{Sum}_i = A_i \oplus Y_i \oplus C_i
    \]
    \[
    C_{i+1} = A_i Y_i + C_i(A_i \oplus Y_i)
    \]
    Where $Y_i$ is the conditioned version of $B_i$ (either $B_i$, $\overline{B_i}$, $0$, or $1$).
  \item \textbf{Operation Multiplexer:} A 4:1 or 2:1 multiplexer selects whether the output $S_i$ receives the adder sum or a logical function.
\end{enumerate}

\begin{center}
\begin{tikzpicture}[scale=0.9, every node/.style={transform shape}]
  % Full adder box
  \draw[thick, fill=blue!10] (0,0) rectangle (2.8,2.2);
  \node at (1.4,1.1) {\textbf{Full Adder}};
  \node[left, font=\scriptsize] at (0,1.8) {$A_i$};
  \node[left, font=\scriptsize] at (0,1.1) {$Y_i$};
  \node[left, font=\scriptsize] at (0,0.4) {$C_i$};
  \node[right, font=\scriptsize] at (2.8,1.6) {$\text{Sum}_i$};
  \node[right, font=\scriptsize] at (2.8,0.5) {$C_{i+1}$};

  % Gates
  \draw[thick, fill=green!10] (0,3.2) rectangle (1.8,4.0);
  \node[font=\scriptsize] at (0.9,3.6) {AND Gate ($A_i B_i$)};

  \draw[thick, fill=green!10] (0,4.4) rectangle (1.8,5.2);
  \node[font=\scriptsize] at (0.9,4.8) {OR Gate ($A_i + B_i$)};

  \draw[thick, fill=green!10] (0,5.6) rectangle (1.8,6.4);
  \node[font=\scriptsize] at (0.9,6.0) {XOR Gate ($A_i \oplus B_i$)};

  % MUX
  \draw[thick, fill=orange!15] (4.5,0.8) -- (5.5,1.2) -- (5.5,5.8) -- (4.5,6.2) -- cycle;
  \node at (5.0,3.5) [rotate=90] {\textbf{Output MUX}};

  % Connections to Mux
  \draw[-{Stealth}] (2.8,1.6) -- (4.5,1.6) node[pos=0.8, above, font=\tiny] {0};
  \draw[-{Stealth}] (1.8,3.6) -- (4.5,3.6) node[pos=0.8, above, font=\tiny] {1};
  \draw[-{Stealth}] (1.8,4.8) -- (4.5,4.8) node[pos=0.8, above, font=\tiny] {2};
  \draw[-{Stealth}] (1.8,6.0) -- (4.5,6.0) node[pos=0.8, above, font=\tiny] {3};

  % Output
  \draw[-{Stealth}, very thick] (5.5,3.5) -- (6.8,3.5) node[right] {$S_i$};
  \draw[-{Stealth}, very thick] (2.8,0.5) -- (6.8,0.5) node[right] {$C_{i+1}$ (to next slice)};

  % Select
  \draw[-{Stealth}] (5.0,0) -- (5.0,1.0) node[pos=0, below, font=\scriptsize] {OpSelect};
\end{tikzpicture}
\end{center}

\subsubsection{2. Connecting Slices into an $n$-Bit Ripple Carry ALU}
In an $n$-bit ripple-carry ALU:
\begin{itemize}
  \item $C_0$ connects to the global carry-in $C_{in}$ (derived from control logic).
  \item Carry cascades sequentially: $C_1 = \text{Cout}_0, \; C_2 = \text{Cout}_1, \dots, C_n = \text{Cout}_{n-1}$.
  \item Total addition propagation delay: $t_{total} = (n-1) t_{carry\_prop} + t_{sum}$.
\end{itemize}

\subsubsection{3. Exact Hardware Derivation of the Four Status Flags}

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l p{4.2cm} p{3.8cm} p{4.8cm}}
\toprule
\textbf{Flag} & \textbf{Hardware Equation} & \textbf{Functional Meaning} & \textbf{Direct Inspection Method} \\
\midrule
\textbf{Carry ($C$)} & $C = C_4 \cdot \text{Arith\_Mode}$ & Unsigned overflow / arithmetic carry-out. & Check carry out of the 4th adder bit. If logical mode, $C = 0$. \\
\textbf{Sign ($S$)} & $S = s_3$ & Negative 2's complement result. & Directly equal to the MSB of the output bus ($s_3$). \\
\textbf{Overflow ($V$)} & $V = (C_3 \oplus C_4) \cdot \text{Arith\_Mode}$ & Signed 2's complement range violation. & Compare carries: if carry into bit 3 $\neq$ carry out of bit 3. \\
\textbf{Zero ($Z$)} & $Z = \overline{s_3 + s_2 + s_1 + s_0}$ & Asserted if all output bits are 0. & 4-input NOR gate on result bus bits $s_3, s_2, s_1, s_0$. \\
\bottomrule
\end{tabularx}
\end{table}

\begin{formulabox}[Mathematical Overflow Equivalence in 4-Bit ALU]
The overflow flag can be generated in two equivalent ways:
\begin{enumerate}
  \item \textbf{From Carry Bits (used inside adder):}
    \[
    V = C_3 \oplus C_4
    \]
  \item \textbf{From Inputs and Result Sign (used in \texttt{ALU.circ}):}
    \[
    V = (A_3 \cdot Y_3 \cdot \overline{s_3}) + (\overline{A_3} \cdot \overline{Y_3} \cdot s_3)
    \]
    When adding two positive numbers ($A_3=0, Y_3=0$), if result is negative ($s_3=1$), $V=1$. When adding two negative numbers ($A_3=1, Y_3=1$), if result is positive ($s_3=0$), $V=1$.
\end{enumerate}
\textbf{Critical Gating Rule:} Because the XOR and OR logical gates also drive output bits, $C$ and $V$ are passed through an AND gate with $\text{Arith\_Mode}$:
\[
C_{flag} = C_4 \cdot \text{Arith\_Mode}, \qquad V_{flag} = V \cdot \text{Arith\_Mode}
\]
where $\text{Arith\_Mode} = 1$ for arithmetic operations and $0$ for logical operations.
\end{formulabox}

\subsection{Internal Circuit Synthesis \& 74xx Gate Implementation}

\subsubsection{Derivation of the Operand $B$ Conditioning Function $Y_i$}
In \texttt{ALU.circ}, the parallel adder always computes $A + Y + C_{in}$. We must synthesize $Y_i$ from $B_i$ and control lines $cs_2, cs_1$:
\begin{itemize}
  \item When $cs_1 = 0$ (Add or Add with carry): $Y_i = B_i$.
  \item When $cs_1 = 1, cs_2 = 0$ (Decrement $A$): $Y_i = 1$ for all bits (so $Y = \texttt{1111}_2 = -1$).
  \item When $cs_1 = 1, cs_2 = 1$ (Subtract with borrow): $Y_i = \overline{B_i}$.
\end{itemize}

Using Karnaugh map minimization, the synthesized equation implemented in \texttt{ALU.circ} using 7404 (NOT), 7408 (AND), and 7432 (OR) is:
\[
Y_i = \overline{cs_1} \cdot B_i + \overline{cs_2} \cdot cs_1 + cs_2 \cdot cs_1 \cdot \overline{B_i}
\]
\textbf{Verification:}
\begin{itemize}
  \item If $cs_1 = 0$: $Y_i = 1 \cdot B_i + 0 + 0 = B_i$ \quad \checkmark
  \item If $cs_2 = 0, cs_1 = 1$: $Y_i = 0 + 1 \cdot 1 + 0 = 1$ \quad \checkmark (All bits set to 1)
  \item If $cs_2 = 1, cs_1 = 1$: $Y_i = 0 + 0 + 1 \cdot 1 \cdot \overline{B_i} = \overline{B_i}$ \quad \checkmark (Bitwise inverted)
\end{itemize}

\subsubsection{Derivation of Carry-In $C_{in}$}
From the mode table, $C_{in}$ must be $1$ \textbf{only} for Add with carry ($cs_2=0, cs_1=0, cs_0=0$):
\[
C_{in} = \overline{cs_2} \cdot \overline{cs_1} \cdot \overline{cs_0}
\]
For Decrement $A$ ($011$), Add ($100$), and Sub with borrow ($111$), $C_{in} = 0$.

\subsubsection{74xx IC Chip Count in \texttt{ALU.circ}}
\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l l c p{7cm}}
\toprule
\textbf{IC Part} & \textbf{Description} & \textbf{Quantity} & \textbf{Exact Role in \texttt{ALU.circ}} \\
\midrule
\textbf{74283} & 4-Bit Binary Full Adder & 1 & Computes $A + Y + C_{in}$ with high-speed internal lookahead carry. \\
\textbf{74157} & Quad 2-to-1 Multiplexer & 2 & Selects between Arithmetic bus and Logical bus; routes XOR vs. OR. \\
\textbf{7408} & Quad 2-Input AND Gate & 3 & Evaluates terms $\overline{cs_1} B_i$, gates $C$ and $V$ flags with arithmetic mode. \\
\textbf{7432} & Quad 2-Input OR Gate & 2 & Computes logical OR, sums terms for $Y_i$, accumulates bits for zero flag. \\
\textbf{7486} & Quad 2-Input XOR Gate & 2 & Computes bitwise XOR, evaluates overflow condition $C_3 \oplus C_4$. \\
\textbf{7404} & Hex Inverter (NOT) & 2 & Inverts $cs_0, cs_1, cs_2, B_i$ and the 4-bit NOR output for Zero flag. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Worked Examples: Bit-Level ALU Tracing}

\begin{examplebox}[Tracing Arithmetic Operations on ALU]
Let $A = \bin{0110} (+6)$ and $B = \bin{0011} (+3)$.

\textbf{Operation 1: Add ($cs_2=1, cs_1=0, cs_0=0$):}
\begin{itemize}
  \item $Y_i = B_i = \bin{0011}$, $C_{in} = 0$.
  \item Adder computation: $\bin{0110} + \bin{0011} + 0 = \bin{1001} (-7)$.
  \item Carries: $C_1=0, C_2=1, C_3=1, C_4=0$.
  \item Flags: $C=0, S=1, V=C_3 \oplus C_4 = 1 \oplus 0 = 1, Z=0$.
  \item \textbf{Interpretation:} Overflow occurred because $+6 + 3 = +9$, which exceeds $+7$!
\end{itemize}

\textbf{Operation 2: Decrement $A$ ($cs_2=0, cs_1=1, cs_0=1$):}
\begin{itemize}
  \item $Y = \bin{1111} (-1)$, $C_{in} = 0$.
  \item Adder computation: $\bin{0110} + \bin{1111} + 0 = \bin{0101} (+5)$.
  \item Carries:
    \begin{itemize}
      \item Bit 0: $0 + 1 + 0 = 1, C_1 = 0$
      \item Bit 1: $1 + 1 + 0 = 0, C_2 = 1$
      \item Bit 2: $1 + 1 + 1 = 1, C_3 = 1$
      \item Bit 3: $0 + 1 + 1 = 0, C_4 = 1$
    \end{itemize}
  \item Flags: $C=1$ (carry generated), $S=0, V=C_3 \oplus C_4 = 1 \oplus 1 = 0, Z=0$.
  \item \textbf{Interpretation:} Correct decrement $6 - 1 = 5$.
\end{itemize}

\textbf{Operation 3: Subtract with Borrow ($cs_2=1, cs_1=1, cs_0=1$):}
\begin{itemize}
  \item $Y = \overline{B} = \overline{\bin{0011}} = \bin{1100}$, $C_{in} = 0$.
  \item Function performed: $A + \overline{B} + 0 = A - B - 1$.
  \item Computation: $\bin{0110} + \bin{1100} + 0 = \bin{0010} (+2)$.
  \item Flags: $C=1, S=0, V=0, Z=0$.
  \item \textbf{Interpretation:} $6 - 3 - 1 = 2$.
\end{itemize}
\end{examplebox}

\begin{examplebox}[Reverse-Engineering Quiz Problem]
\textbf{Problem:} Given an unknown operation in \texttt{ALU.circ}, inputs are $A = \bin{1000} (-8), B = \bin{0001} (+1)$. The observed outputs are:
\[
S = \bin{0111}, \quad C = 0, \quad S_{flag} = 0, \quad V = 1, \quad Z = 0
\]
Determine which operation was performed and the control code $cs_2, cs_1, cs_0$.

\textbf{Solution:}
\begin{enumerate}
  \item Notice that $V=1$, which means an \textbf{arithmetic operation} was performed (since $V=0$ in logical mode).
  \item Result is $S = \bin{0111} (+7)$.
  \item Check candidate arithmetic functions:
    \begin{itemize}
      \item Add: $-8 + 1 = -7 = \bin{1001} \neq \bin{0111}$.
      \item Add with carry: $-8 + 1 + 1 = -6 \neq \bin{0111}$.
      \item Decrement $A$: $-8 - 1 = -9$. In 4-bit 2's complement: $\bin{1000} + \bin{1111} = \bin{0111} (+7)$!
        Carries: Bit 3 receives carry 0, produces carry 0? Let's check:
        $1 + 1 = 0$, carry out $C_4 = 1$? Wait:
        $\bin{1000} + \bin{1111}$:
        Bit 0: $0+1=1, C_1=0$. Bit 1: $0+1=1, C_2=0$. Bit 2: $0+1=1, C_3=0$. Bit 3: $1+1+0=0, C_4=1$.
        Sum would be $\bin{0111}$. $C_3 = 0, C_4 = 1 \implies V = 0 \oplus 1 = 1$.
        $C = 1$. But the problem states $C=0$.
      \item Sub with borrow: $A - B - 1 = -8 - 1 - 1 = -10 \implies \bin{1000} + \bin{1110} = \bin{0110} \neq \bin{0111}$.
    \end{itemize}
  \item Therefore, Decrement $A$ produces $S = \bin{0111}$ and $V=1$. If $C=1$, the control lines are $cs_2=0, cs_1=1, cs_0=1$.
\end{enumerate}
\end{examplebox}

\begin{quiztrapbox}[ALU Implementation Traps]
\begin{itemize}
  \item \textbf{Subtract with Borrow vs. Regular Subtract:} Regular subtraction is $A - B = A + \overline{B} + 1$ ($C_{in}=1$). But the assignment implements \textbf{Subtract with Borrow}, which is $A - B - 1 = A + \overline{B} + 0$ ($C_{in}=0$). Do not accidentally add 1!
  \item \textbf{Decrement $A$ implementation:} In textbook ALUs, decrement is often $A + \texttt{1111}$ with $C_{in}=0$. In some designs, it is $A + 0$ with $C_{in}$ inverted. Always verify that $Y=\texttt{1111}$ and $C_{in}=0$ for this circuit.
  \item \textbf{Don't-Care on $cs_2$ during Logical Mode:} For XOR ($cs_1=0, cs_0=1$) and OR ($cs_1=1, cs_0=0$), the $cs_2$ input is an explicit \textbf{Don't Care ($X$)}. A quiz question may ask what happens if $cs_2=1$ or $cs_2=0$ while $cs_1=1, cs_0=0$: the output is \textbf{unaffected} (remains Bitwise OR).
\end{itemize}
\end{quiztrapbox}
"""
