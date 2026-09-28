SEC4_FPA = r"""
\section{Assignment 2 — 16-Bit Floating Point Adder (FPA)}

\subsection{FP16 Format Specification \& Field Layout}

Assignment 2 implements a 16-bit floating-point adder circuit modeled after the IEEE-754 half-precision standard:

\begin{center}
\begin{tikzpicture}[scale=0.85, every node/.style={transform shape}]
  \draw[thick, fill=red!15] (0,0) rectangle (1.2,1.0) node[pos=0.5] {\textbf{S}};
  \draw[thick, fill=blue!15] (1.2,0) rectangle (5.0,1.0) node[pos=0.5] {\textbf{Exponent $E$ (5 bits)}};
  \draw[thick, fill=green!15] (5.0,0) rectangle (14.0,1.0) node[pos=0.5] {\textbf{Fraction / Mantissa $F$ (10 bits)}};

  \node[above, font=\scriptsize] at (0.6, 1.0) {Bit 15};
  \node[above, font=\scriptsize] at (3.1, 1.0) {Bits 14--10 (Bias = 15)};
  \node[above, font=\scriptsize] at (9.5, 1.0) {Bits 9--0 (Implicit $1.F$)};
\end{tikzpicture}
\end{center}

\begin{formulabox}[FP16 Mathematical Value Formula]
For a normalized 16-bit floating-point number:
\[
V = (-1)^S \times \left(1 + \sum_{i=1}^{10} F_{10-i} 2^{-i}\right) \times 2^{E - 15}
\]
\begin{itemize}
  \item \textbf{Sign Bit ($S$):} Bit 15 ($0 = \text{Positive}$, $1 = \text{Negative}$).
  \item \textbf{Exponent Field ($E$):} 5 bits ($0 \le E \le 31$). Excess-15 biased: $E_{\text{actual}} = E - 15$.
  \item \textbf{Fraction Field ($F$):} 10 bits. Normal numbers assume an \textbf{implicit leading 1} ($1.F$).
  \item \textbf{Dynamic Range:}
    \begin{itemize}
      \item Smallest positive normalized: $E = 1, F = 0 \implies 1.0 \times 2^{-14} \approx 6.1035 \times 10^{-5}$.
      \item Largest positive finite: $E = 30, F = \text{all 1s} \implies (2 - 2^{-10}) \times 2^{15} = 65504$.
      \item $E = 31$ (\texttt{11111}): Reserved for Infinity / Exponent Overflow.
      \item $E = 0$ (\texttt{00000}): Reserved for Zero / Subnormals / Exponent Underflow.
    \end{itemize}
\end{itemize}
\end{formulabox}

\subsection{FPA Viva Essentials: Conversion, Addition \& Subtraction}

\begin{vivabox}[Core Viva Topic: Manual Floating-Point Arithmetic]
The lab viva explicitly required students to:
\begin{enumerate}
  \item Convert decimal numbers into 16-bit binary floating-point representation.
  \item Perform step-by-step floating-point addition (alignment, normalization, rounding).
  \item Perform floating-point subtraction and trace catastrophic cancellation.
\end{enumerate}
\end{vivabox}

\subsubsection{1. Step-by-Step Decimal $\to$ Binary Float Conversion Procedure}
\begin{enumerate}
  \item \textbf{Record Sign Bit ($S$):} $S = 0$ if number is positive; $S = 1$ if negative.
  \item \textbf{Convert Integer Part to Binary:} Successive division by 2.
  \item \textbf{Convert Fractional Part to Binary:} Successive multiplication by 2, recording integer overflow bits.
  \item \textbf{Normalize the Binary Number:} Shift radix point until there is exactly one non-zero bit to the left of the radix point: $1.F \times 2^p$.
  \item \textbf{Compute Biased Exponent:} Add bias 15 to the exponent:
    \[
    E = p + 15
    \]
    Convert $E$ to a 5-bit binary string.
  \item \textbf{Extract 10-Bit Fraction:} Take the first 10 bits immediately following the radix point. If shorter than 10 bits, append trailing zeros.
  \item \textbf{Pack into 16 Bits:} Combine $[S][E_4 E_3 E_2 E_1 E_0][F_9 F_8 \dots F_0]$.
\end{enumerate}

\begin{examplebox}[Decimal to FP16 Conversion ($+12.5$)]
Convert $+12.5$ to 16-bit FP16:
\begin{enumerate}
  \item $S = 0$ (positive).
  \item Integer part $12 = \bin{1100}$.
  \item Fractional part $0.5 \times 2 = 1.0 \implies \bin{0.1}$.
  \item Combined binary: $\bin{1100.1}$.
  \item Normalize: $\bin{1100.1} = \bin{1.1001} \times 2^3 \implies p = 3$.
  \item Exponent: $E = 3 + 15 = 18 = \bin{10010}$.
  \item Fraction: Drop leading 1 $\implies \bin{1001000000}$ (padded to 10 bits).
  \item Final 16-bit word:
    \[
    \texttt{0 \quad 10010 \quad 1001000000} \implies \hex{4A40}
    \]
\end{enumerate}
\end{examplebox}

\subsubsection{2. Complete Floating-Point Addition Algorithm}

\begin{formulabox}[9-Step Floating-Point Addition Pipeline]
\begin{enumerate}
  \item \textbf{Unpack \& Restore Implicit 1:} Unpack $S_A, E_A, F_A$ and $S_B, E_B, F_B$. Form 11-bit significands $M_A = 1.F_A$ and $M_B = 1.F_B$.
  \item \textbf{Compare Exponents:}
    \[
    \Delta E = |E_A - E_B|
    \]
    Determine the operand with the larger exponent ($E_{large}$) and smaller exponent ($E_{small}$).
  \item \textbf{Align Significands:} Right-shift the significand of the smaller operand by $\Delta E$ bit positions.
  \item \textbf{Extract Guard ($G$), Round ($R$), and Sticky ($S$) Bits:}
    \begin{itemize}
      \item $G =$ First bit shifted out past the 10th fraction bit.
      \item $R =$ Second bit shifted out.
      \item $S =$ Logical OR of all remaining bits shifted past $R$.
    \end{itemize}
  \item \textbf{Determine Effective Operation:}
    \[
    \text{Effective\_Op} = S_A \oplus S_B
    \]
    If $S_A = S_B$, perform \textbf{Significand Addition}. If $S_A \neq S_B$, perform \textbf{Significand Subtraction} ($M_{larger} - M_{smaller\_shifted}$).
  \item \textbf{Perform 14-Bit Arithmetic:} Carry out addition or subtraction in the extended internal datapath.
  \item \textbf{Post-Sum Normalization:}
    \begin{itemize}
      \item \textbf{Carry Out ($\ge 2.0$):} Right-shift sum by 1 bit, increment exponent: $E = E + 1$.
      \item \textbf{Cancellation ($< 1.0$):} Count leading zeros ($Z$). Left-shift sum by $Z$ bits, decrement exponent: $E = E - Z$.
    \end{itemize}
  \item \textbf{Rounding (Round to Nearest, Ties to Even):} Round up if $G = 1$ and $(R \lor S \lor \text{LSB})$. If rounding generates a carry out of the significand, shift right by 1 and increment exponent.
  \item \textbf{Range Check \& Packing:} Check for Overflow ($E \ge 31$) or Underflow ($E \le 0$). Pack $[S_{res}][E_{res}][F_{res}]$ into 16 bits.
\end{enumerate}
\end{formulabox}

\subsubsection{3. Floating-Point Subtraction \& Sign Rules}
Floating point subtraction $A - B$ is evaluated as $A + (-B)$ by simply inverting the sign bit of operand $B$: $S_B' = \overline{S_B}$.
The relationship between operand signs and effective operations is summarized below:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l c c c c l}
\toprule
\textbf{Expression} & $S_A$ & $S_B$ & \textbf{Effective Op} & \textbf{Result Sign Formula} & \textbf{Notes} \\
\midrule
$A + B$ & 0 & 0 & Addition & $0$ (Positive) & True sum; potential carry overflow. \\
$A + B$ & 1 & 1 & Addition & $1$ (Negative) & True sum; potential carry overflow. \\
$A - B$ & 0 & 0 & Subtraction & $\text{Sign of } |A| - |B|$ & Cancellation possible; requires LZD. \\
$A - B$ & 0 & 1 & Addition & $0$ (Positive) & Equivalent to $A + |B|$. \\
$A - B$ & 1 & 0 & Addition & $1$ (Negative) & Equivalent to $-(|A| + |B|)$. \\
$A - B$ & 1 & 1 & Subtraction & $\text{Sign of } |B| - |A|$ & Cancellation possible. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Internal Circuit Subcircuits \& Dataflow in \texttt{FPA3.circ}}

The repository implementation \texttt{FPA3.circ} is organized into three pipeline stages:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l l p{4.5cm} p{4.2cm}}
\toprule
\textbf{Stage} & \textbf{Subcircuit} & \textbf{Inputs $\to$ Outputs} & \textbf{Hardware Function} \\
\midrule
\multirow{5}{*}{\textbf{STAGE 1}} & \texttt{unpack} & \texttt{float[15:0]} $\to$ $S, E[4:0], F[9:0]$ & Splits 16-bit word; appends implicit 1 to form 11-bit significand. \\
& \texttt{exp\_comparator} & $E_A, E_B \to \Delta E, \text{E1\_greater}$ & 5-bit magnitude comparator and subtractor for alignment shift amount. \\
& \texttt{shift\_clamp} & $\Delta E[4:0] \to \text{shift}[3:0]$ & Clamps shifts $> 13$ to 13 to prevent shifter overflow. \\
& \texttt{sign\_logic} & $S_A, S_B, \text{E1\_greater} \to \text{op}, S_{res}$ & Evaluates effective add/sub and tentative result sign. \\
& \texttt{prepare\_operands} & $A[15:0], B[15:0] \to \text{operands, controls}$ & Top-level Stage 1 wrapper. \\
\midrule
\multirow{6}{*}{\textbf{STAGE 2}} & \texttt{align} & $M[13:0], \text{shift}[3:0] \to M_{aligned}[13:0]$ & Barrel shifter right-shifting smaller significand. \\
& \texttt{sticky\_calc} & $M[13:0], \text{shift}[3:0] \to \text{Sticky}$ & OR-reduces all bits discarded past the Round bit. \\
& \texttt{bigALU} & $A[13:0], B[13:0], \text{sub} \to \text{Sum}[13:0], C_{out}$ & 14-bit parallel adder/subtractor. \\
& \texttt{normalizer\_overflow} & $\text{Sum}, E, C_{out} \to \text{Sum}_{norm}, E_{norm}$ & Shifts right by 1 and increments $E$ if sum $\ge 2.0$. \\
& \texttt{leading\_zero\_detector}& $M[13:0] \to \text{zeros}[3:0], \text{nonzero}$ & Priority encoder counting leading zeros after cancellation. \\
& \texttt{normalizer\_underflow} & $M, E, \text{zeros} \to M_{norm}, E_{norm}$ & Left-shifts sum and decrements exponent. \\
\midrule
\multirow{4}{*}{\textbf{STAGE 3}} & \texttt{rounder} & $M_{norm}[13:0], \text{Sticky} \to M_{round}[10:0], C_{rnd}$ & Round to nearest, ties to even using $G, R, S$ bits. \\
& \texttt{range\_check} & $E_{final}[4:0] \to \text{Overflow}, \text{Underflow}$ & Asserts Overflow if $E \ge 31$; Underflow if $E \le 0$. \\
& \texttt{packer} & $S, E[4:0], M[10:0] \to \text{result}[15:0]$ & Packs fields back into 16-bit word. \\
& \texttt{round\_and\_pack} & Stage 2 outputs $\to$ \texttt{sum}, flags & Top-level Stage 3 wrapper. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{14-Bit Extended Significand \& Guard, Round, Sticky (G, R, S) Logic}

In \texttt{FPA3.circ}, significands are expanded to 14 bits during Stage 2:
\[
\text{Significand}[13:0] = [\; \underbrace{\text{Bit 13}}_{\text{Carry Out}} \;\; \underbrace{\text{Bit 12}}_{\text{Hidden 1}} \;\; \underbrace{\text{Bits 11:2}}_{10\text{ Fraction Bits}} \;\; \underbrace{\text{Bit 1}}_{\text{Guard } (G)} \;\; \underbrace{\text{Bit 0}}_{\text{Round } (R)} \;]
\]
\begin{itemize}
  \item \textbf{Bit 2 is the LSB} of the unrounded 10-bit fraction field.
  \item \textbf{Bit 1 is the Guard Bit ($G$):} First bit shifted out beyond the fraction.
  \item \textbf{Bit 0 is the Round Bit ($R$):} Second bit shifted out.
  \item \textbf{Sticky Bit ($S$):} A separate 1-bit line that remains $1$ if \textbf{any} non-zero bit is shifted past Bit 0:
    \[
    S = \bigvee \text{all bits shifted past Round bit}
    \]
\end{itemize}

\begin{formulabox}[Round to Nearest, Ties to Even (RNE) Boolean Logic]
The rounder increments the 10-bit fraction by 1 if and only if:
\[
\text{Round\_Up} = G \cdot (R + S + \text{LSB}) = G \cdot (R + S + \text{Bit 2})
\]
\textbf{Intuition:}
\begin{itemize}
  \item If $G = 0$: Value is strictly less than halfway $\implies$ \textbf{Round down (truncate)}.
  \item If $G = 1$ and $(R = 1 \text{ or } S = 1)$: Value is strictly greater than halfway $\implies$ \textbf{Round up}.
  \item If $G = 1, R = 0, S = 0$: Value is \textbf{exactly halfway (tie)}. Round up only if LSB is $1$ (odd) to make it even!
\end{itemize}
\end{formulabox}

\subsection{Detailed Walkthrough of All 5 Official Test Cases}

The following 5 test cases represent the official verification suite in \texttt{CSE210\_Assignment2testcases.pdf}.

\subsubsection{Test 1: Normal Addition (No Normalization Required)}
\textbf{Calculation:} $12.0 + 0.5 = 12.5$
\begin{itemize}
  \item Input 1 ($12.0$): \texttt{0 10010 1000000000} ($1.100_2 \times 2^3$, $E_1 = 18$).
  \item Input 2 ($0.5$): \texttt{0 01110 0000000000} ($1.000_2 \times 2^{-1}$, $E_2 = 14$).
  \item Exponent Difference: $\Delta E = 18 - 14 = 4$.
  \item Alignment: Right-shift Input 2 mantissa by 4:
    \[
    M_1 = 1.1000000000_2
    \]
    \[
    M_2 = 0.0001000000_2
    \]
  \item Sum: $1.1000000000 + 0.0001000000 = 1.1001000000_2$.
  \item Normalization: $1.1001_2$ is already in $[1.0, 2.0)$ format. Exponent remains $E = 18$.
  \item Expected Output ($12.5$): \texttt{0 10010 1001000000} (\hex{4A40}). Flags: Ovf=0, Unf=0.
\end{itemize}

\subsubsection{Test 2: Addition Requiring Normalization (Sum $\ge 2.0$)}
\textbf{Calculation:} $15.0 + 1.0 = 16.0$
\begin{itemize}
  \item Input 1 ($15.0$): \texttt{0 10010 1110000000} ($1.111_2 \times 2^3$, $E_1 = 18$).
  \item Input 2 ($1.0$): \texttt{0 01111 0000000000} ($1.000_2 \times 2^0$, $E_2 = 15$).
  \item $\Delta E = 18 - 15 = 3$. Right-shift Input 2 by 3: $M_2 = 0.0010000000_2$.
  \item 14-bit Sum: $1.1110000000 + 0.0010000000 = 10.0000000000_2$ (Carry out generated!).
  \item Normalization: Right-shift sum by 1: $10.0000000000 \to 1.0000000000_2$.
  \item Exponent Increment: $E = 18 + 1 = 19 = \bin{10011}$.
  \item Expected Output ($16.0$): \texttt{0 10011 0000000000} (\hex{4C00}). Flags: Ovf=0, Unf=0.
\end{itemize}

\subsubsection{Test 3: Addition Requiring Rounding (Sticky Bit Trigger)}
\textbf{Calculation:} $16.0 + 0.01171875$
\begin{itemize}
  \item Input 1 ($16.0$): \texttt{0 10011 0000000000} ($1.0_2 \times 2^4$, $E_1 = 19$).
  \item Input 2 ($0.01171875 = 3 \times 2^{-8} = 1.1_2 \times 2^{-7}$): \texttt{0 01000 1000000000} ($E_2 = 8$).
  \item $\Delta E = 19 - 8 = 11$.
  \item Shift Input 2 right by 11: Bits fall past the 10 fraction bits into Guard, Round, and Sticky positions.
  \item Guard $= 1$, Sticky $= 1 \implies \text{Round\_Up} = 1 \cdot (0 + 1 + 0) = 1$.
  \item Fraction is incremented by 1: $0000000000 + 1 = 0000000001$.
  \item Expected Output: \texttt{0 10011 0000000001} (\hex{4C01}).
\end{itemize}

\subsubsection{Test 4: Overflow Flag Verification}
\textbf{Calculation:} Max Positive $+$ Max Positive
\begin{itemize}
  \item Input 1: \texttt{0 11110 1111111111} ($E_1 = 30$, Max finite float).
  \item Input 2: \texttt{0 11110 1111111111} ($E_2 = 30$).
  \item Adding equal exponents generates a carry out ($\ge 2.0$), requiring an exponent increment:
    \[
    E_{\text{new}} = 30 + 1 = 31 = \bin{11111}
    \]
  \item Range check detects $E \ge 31$.
  \item Expected Output: \textbf{OVERFLOW FLAG = ON (1)}.
\end{itemize}

\subsubsection{Test 5: Underflow Flag Verification (Catastrophic Cancellation)}
\textbf{Calculation:} $A - B$ (Subtracting two nearly identical small numbers)
\begin{itemize}
  \item Input 1 ($A$): \texttt{0 01010 0000000001} ($1.0000000001_2 \times 2^{-5}$, $E = 10$).
  \item Input 2 ($-B$): \texttt{1 01010 0000000000} ($-1.0000000000_2 \times 2^{-5}$, $E = 10$).
  \item $\Delta E = 0$. Effective subtraction:
    \[
    1.0000000001_2 - 1.0000000000_2 = 0.0000000001_2
    \]
  \item Catastrophic cancellation leaves 9 leading zeros!
  \item Normalization requires left-shifting by 10 bit positions to restore the implicit 1:
    \[
    E_{\text{norm}} = 10 - 10 = 0 = \bin{00000}
    \]
  \item Range check detects $E \le 0$.
  \item Expected Output: \textbf{UNDERFLOW FLAG = ON (1)}.
\end{itemize}

\begin{quiztrapbox}[FPA Traps]
\begin{itemize}
  \item \textbf{Implicit 1 in Addition/Subtraction:} You \textbf{must restore the implicit 1} before shifting and adding. Never add the raw 10-bit fraction fields directly!
  \item \textbf{Sticky Bit Propagation:} If you right-shift a bit vector, the sticky bit is NOT just the last bit shifted out; it is the logical OR of \textbf{all} bits shifted past Round! Once asserted, it stays 1!
  \item \textbf{Exponent Bias of 15:} For a 5-bit exponent, the bias is $2^{5-1} - 1 = 15$ (NOT 127 as in 32-bit single precision).
\end{itemize}
\end{quiztrapbox}
"""
