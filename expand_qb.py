#!/usr/bin/env python3
"""
Script to write a comprehensive 75-question question bank for CSE210 Master Notes.
"""

content = r"""SEC10_QUESTION_BANK = r'''
\section{Comprehensive Question Bank (75 High-Yield Practice Problems)}

\subsection{Category A: Conceptual Multiple-Choice Questions (MCQs)}

\begin{quizprob}[Q1 $\bigstar$ HIGH PROBABILITY: Overflow Condition in 2's Complement]
Under what condition does an $n$-bit 2's complement adder assert the signed overflow flag $V$?
\begin{enumerate}[label=(\Alph*)]
  \item When the carry-out from the most significant bit ($C_n$) is 1.
  \item When the carry-in to the sign bit equals the carry-out from the sign bit.
  \item When $C_{n-1} \oplus C_n = 1$.
  \item When adding two numbers with opposite signs.
\end{enumerate}
\textbf{Answer: (C)} \\
\textbf{Explanation:} Signed overflow occurs when the carry into the sign bit ($C_{n-1}$) differs from the carry out of the sign bit ($C_n$). When adding numbers with opposite signs, overflow is mathematically impossible.
\end{quizprob}

\begin{quizprob}[Q2 $\bigstar$ VIVA-STYLE: ALU Logical Operation Flags]
In \texttt{ALU.circ}, what are the values of status flags $C$ and $V$ during a bitwise XOR operation ($cs_2=X, cs_1=0, cs_0=1$)?
\begin{enumerate}[label=(\Alph*)]
  \item $C = 1, V = 1$
  \item $C = 0, V = 0$
  \item $C = \text{MSB of result}, V = 0$
  \item Depends on the operands $A$ and $B$.
\end{enumerate}
\textbf{Answer: (B)} \\
\textbf{Explanation:} Status flags $C$ and $V$ are passed through an AND gate with $\text{Arith\_Mode}$. Since bitwise XOR is a logical operation, $\text{Arith\_Mode} = 0$, forcing $C = 0$ and $V = 0$.
\end{quizprob}

\begin{quizprob}[Q3: FP16 Exponent Bias]
In the 16-bit floating-point format specified in Assignment 2, what is the exponent bias?
\begin{enumerate}[label=(\Alph*)]
  \item 127
  \item 31
  \item 15
  \item 16
\end{enumerate}
\textbf{Answer: (C)} \\
\textbf{Explanation:} For a 5-bit exponent field, standard excess-$K$ bias is $2^{k-1} - 1 = 2^{5-1} - 1 = 15$.
\end{quizprob}

\begin{quizprob}[Q4 $\bigstar$ HIGH PROBABILITY: MIPS Branch Offset Addressing]
In the custom 4-bit MIPS architecture, if an instruction at ROM address \hex{0A} is \texttt{beq \$t0, \$t1, -3}, what is the target PC address if the branch is taken?
\begin{enumerate}[label=(\Alph*)]
  \item \hex{07}
  \item \hex{08}
  \item \hex{0E}
  \item \hex{06}
\end{enumerate}
\textbf{Answer: (B)} \\
\textbf{Explanation:} Branch targets in this processor are calculated as $PC_{\text{target}} = (PC + 1) + \text{offset}$. Here, $PC + 1 = \hex{0A} + 1 = \hex{0B} = 11$. Target $= 11 + (-3) = 8 = \hex{08}$.
\end{quizprob}

\begin{quizprob}[Q5 $\bigstar$ VIVA-STYLE: Control Signals for Memory Store]
Which of the following control signal configurations corresponds to instruction \inst{sw} in \texttt{MIPS.circ}?
\begin{enumerate}[label=(\Alph*)]
  \item $\text{RegWrite}=1, \text{MemRead}=1, \text{MemWrite}=0, \text{MemToReg}=1$
  \item $\text{RegWrite}=0, \text{MemRead}=0, \text{MemWrite}=1, \text{MemToReg}=0$
  \item $\text{RegWrite}=1, \text{MemRead}=0, \text{MemWrite}=1, \text{MemToReg}=0$
  \item $\text{RegWrite}=0, \text{MemRead}=1, \text{MemWrite}=0, \text{MemToReg}=0$
\end{enumerate}
\textbf{Answer: (B)} \\
\textbf{Explanation:} \inst{sw} stores a register value into memory. It does not update any register ($\text{RegWrite}=0$), does not read from memory ($\text{MemRead}=0$), asserts memory write ($\text{MemWrite}=1$), and sets $\text{MemToReg}=0$.
\end{quizprob}

\begin{quizprob}[Q6: Recursive Procedure Calling in MIPS]
In standard 32-bit MIPS assembly, why must a recursive function save \reg{\$ra} on the stack?
\begin{enumerate}[label=(\Alph*)]
  \item Because \reg{\$ra} contains the base address of the array.
  \item Because \inst{jal} automatically overwrites \reg{\$ra} with the address of the next instruction.
  \item Because \reg{\$ra} is required by the hardware ALU to perform return addition.
  \item Because the OS kernel clears \reg{\$ra} on every clock tick.
\end{enumerate}
\textbf{Answer: (B)} \\
\textbf{Explanation:} When a function calls another function or itself using \inst{jal}, the return address register \reg{\$ra} is overwritten. Without saving the original \reg{\$ra} on the stack, the function cannot return to its caller.
\end{quizprob}

\begin{quizprob}[Q7: Hardware Stack Pointer Behavior]
In the custom 4-bit MIPS processor, how does the hardware stack pointer (\reg{\$sp}) update during a \inst{push} instruction?
\begin{enumerate}[label=(\Alph*)]
  \item Decrements by 4 bytes.
  \item Increments by 1 word.
  \item Decrements by 1 address location after writing to memory.
  \item Remains constant; software must update it.
\end{enumerate}
\textbf{Answer: (C)} \\
\textbf{Explanation:} The hardware stack pointer is initialized to \hex{FF} and grows downwards. When executing \inst{push}, the hardware automatically writes data to $\text{Mem}[SP]$ and decrements \reg{\$sp} by 1.
\end{quizprob}

\begin{quizprob}[Q8: 74-Series Adder IC Specification]
Which integrated circuit provides the core 4-bit parallel arithmetic addition in \texttt{ALU.circ}?
\begin{enumerate}[label=(\Alph*)]
  \item 7408 Quad AND
  \item 74157 Quad 2:1 Multiplexer
  \item 74283 4-Bit Binary Full Adder with Fast Carry
  \item 7486 Quad XOR
\end{enumerate}
\textbf{Answer: (C)} \\
\textbf{Explanation:} The 74283 is an MSI 4-bit binary adder with internal fast lookahead carry.
\end{quizprob}

\subsection{Category B: Numerical \& Problem-Solving Questions}

\begin{quizprob}[Q9 $\bigstar$ HIGH PROBABILITY: Two's Complement Range Boundaries]
What are the minimum and maximum representable values for a 4-bit two's complement integer, and what happens when you negate the minimum value? \\
\textbf{Answer: Minimum $= -8$ (\texttt{1000}); Maximum $= +7$ (\texttt{0111}).} \\
\textbf{Explanation:} Negating $-8$ requires computing $\overline{\texttt{1000}} + 1 = \texttt{0111} + 1 = \texttt{1000} = -8$. Because $+8$ does not fit in 4 bits signed, the operation causes \textbf{signed overflow ($V=1$)}.
\end{quizprob}

\begin{quizprob}[Q10: FP16 Range Extremes]
Calculate the decimal equivalent of the largest finite positive normalized number representable in FP16 ($S=0, E=\bin{11110}, F=\bin{1111111111}$). \\
\textbf{Answer: 65,504} \\
\textbf{Explanation:}
$E = 30 \implies E_{\text{actual}} = 30 - 15 = 15$. \\
$F = \sum_{i=1}^{10} 2^{-i} = 1 - 2^{-10}$. \\
Significand $= 1 + (1 - 2^{-10}) = 2 - 2^{-10} = \frac{2047}{1024}$. \\
Value $= \left(2 - \frac{1}{1024}\right) \times 2^{15} = 2^{16} - 2^5 = 65,536 - 32 = 65,504$.
\end{quizprob}

\begin{quizprob}[Q11: 4-Bit Branch Offset Limits]
In Assignment 3, what is the maximum number of instructions ahead and behind that a conditional branch can target without triggering far-branch expansion? \\
\textbf{Answer: 7 instructions ahead, 8 instructions behind.} \\
\textbf{Explanation:} The branch offset is a 4-bit signed integer, spanning $[-8, +7]$. Since $PC_{\text{target}} = (PC + 1) + \text{offset}$, the maximum forward leap is $(PC + 1) + 7 = PC + 8$, and the maximum backward leap is $(PC + 1) - 8 = PC - 7$.
\end{quizprob}

\begin{quizprob}[Q12: 74283 Full Adder Carry Delay]
Suppose a 1-bit full adder slice has a carry propagation delay of $t_c = 4\text{ ns}$ and a sum generation delay of $t_s = 6\text{ ns}$. In a 4-bit ripple-carry adder, what is the worst-case propagation delay from inputs to the final sum bit $S_3$? \\
\textbf{Answer: 18 ns} \\
\textbf{Explanation:} Carry ripples through slices 0, 1, and 2 ($3 \times 4\text{ ns} = 12\text{ ns}$), and then slice 3 generates the sum ($12\text{ ns} + 6\text{ ns} = 18\text{ ns}$).
\end{quizprob}

\begin{quizprob}[Q13: FP16 Smallest Normalized Number]
What is the smallest positive normalized value representable in FP16? \\
\textbf{Answer: $2^{-14} \approx 6.1035 \times 10^{-5}$} \\
\textbf{Explanation:} Smallest normalized number has $E = 1$ ($E_{\text{actual}} = 1 - 15 = -14$) and $F = 0$. Value $= 1.0 \times 2^{-14} = \frac{1}{16384} \approx 6.1035 \times 10^{-5}$.
\end{quizprob}

\begin{quizprob}[Q14: Maximum Instruction Memory in 4-Bit MIPS]
Given that the address bus in Assignment 3 is 8 bits wide, how many 16-bit instructions can the processor address? \\
\textbf{Answer: 256 instructions (addresses \hex{00} to \hex{FF})} \\
\textbf{Explanation:} An 8-bit address bus uniquely addresses $2^8 = 256$ distinct word locations.
\end{quizprob}

\begin{quizprob}[Q15: Byte Offset in Standard 32-Bit MIPS Array]
If an integer array $A$ starts at base address \hex{10010000}, what is the exact byte address of $A[5]$? \\
\textbf{Answer: \hex{10010014}} \\
\textbf{Explanation:} Each integer is 4 bytes. Offset $= 5 \times 4 = 20 = \hex{14}$. Address $= \hex{10010000} + \hex{14} = \hex{10010014}$.
\end{quizprob}

\begin{quizprob}[Q16: Stack Memory Boundaries in 4-Bit MIPS]
If the stack pointer starts at \hex{FF} and 4 values are pushed without any popping, what is the new value of \reg{\$sp}? \\
\textbf{Answer: \hex{FB}} \\
\textbf{Explanation:} Each push decrements \reg{\$sp} by 1: $\hex{FF} - 4 = \hex{FB}$.
\end{quizprob}

\subsection{Category C: Binary Representation \& Conversion}

\begin{quizprob}[Q17 $\bigstar$ VIVA-STYLE: Decimal to FP16 Conversion]
Convert decimal $-6.75$ into 16-bit FP16 representation. Show all steps explicitly. \\
\textbf{Answer: \texttt{1 10001 1011000000} (\hex{C6C0})} \\
\textbf{Explanation:}
\begin{enumerate}
  \item Negative sign $\implies S = 1$.
  \item Integer part: $6 = \bin{110}$.
  \item Fractional part: $0.75 = 0.5 + 0.25 = \bin{0.11}$.
  \item Combined binary: $\bin{110.11}$.
  \item Normalized form: $\bin{1.1011} \times 2^2 \implies p = 2$.
  \item Biased exponent: $E = 2 + 15 = 17 = \bin{10001}$.
  \item Fraction (drop leading 1): $1011000000$ (10 bits).
  \item Encoded 16-bit word: \texttt{1 10001 1011000000} $= \hex{C6C0}$.
\end{enumerate}
\end{quizprob}

\begin{quizprob}[Q18: FP16 to Decimal Conversion]
Decode the 16-bit word \hex{3C00} into its decimal value. \\
\textbf{Answer: $+1.0$} \\
\textbf{Explanation:}
Binary: \texttt{0 01111 0000000000}.
$S = 0$ (positive). $E = \bin{01111} = 15$. Actual exponent $= 15 - 15 = 0$.
Fraction $= \bin{0000000000} \implies$ Significand $= 1.0_2$.
Value $= +1.0 \times 2^0 = 1.0$.
\end{quizprob}

\begin{quizprob}[Q19: Sign Extension of Negative Nibble]
What is the 8-bit hexadecimal result of sign-extending the 4-bit value \texttt{1011}? \\
\textbf{Answer: \hex{FB}} \\
\textbf{Explanation:} The MSB is $1$ (negative, $-5$). Sign-extending replicates the 1 into bits 7--4: \texttt{1111 1011} $= \hex{FB}$ (which represents $-5$ in 8-bit 2's complement).
\end{quizprob}

\begin{quizprob}[Q20: Sign Extension of Positive Nibble]
What is the 8-bit hexadecimal result of sign-extending the 4-bit value \texttt{0110}? \\
\textbf{Answer: \hex{06}} \\
\textbf{Explanation:} The MSB is $0$ (positive, $+6$). Sign-extending replicates the 0 into bits 7--4: \texttt{0000 0110} $= \hex{06}$.
\end{quizprob}

\begin{quizprob}[Q21: Decimal $+12.5$ to FP16]
Encode $+12.5$ into FP16 format. \\
\textbf{Answer: \texttt{0 10010 1001000000} (\hex{4A40})} \\
\textbf{Explanation:} $12.5 = 1.1001_2 \times 2^3$. $S=0, E=3+15=18=\bin{10010}, F=\bin{1001000000}$.
\end{quizprob}

\begin{quizprob}[Q22: Decimal $+0.5$ to FP16]
Encode $+0.5$ into FP16 format. \\
\textbf{Answer: \texttt{0 01110 0000000000} (\hex{3800})} \\
\textbf{Explanation:} $0.5 = 1.0_2 \times 2^{-1}$. $S=0, E=-1+15=14=\bin{01110}, F=\bin{0000000000}$.
\end{quizprob}

\begin{quizprob}[Q23: Special FP16 Representations]
What do the bit patterns \hex{0000} and \hex{7C00} represent in IEEE FP16? \\
\textbf{Answer: \hex{0000} represents $+0.0$; \hex{7C00} represents $+\infty$ (Positive Infinity).} \\
\textbf{Explanation:} \hex{0000} has $E=0, F=0$. \hex{7C00} has $S=0, E=31 (\bin{11111}), F=0$, which is the standard IEEE-754 encoding for $+\infty$.
\end{quizprob}

\subsection{Category D: ALU Hardware Tracing \& Flags}

\begin{quizprob}[Q24 $\bigstar$ VIVA-STYLE: Tracing Decrement A on ALU]
Given $A = \bin{0000} (0)$ and $B = \bin{0101} (5)$ with control signals $cs_2=0, cs_1=1, cs_0=1$. Determine the 4-bit output $S[3:0]$ and status flags $C, S, V, Z$. \\
\textbf{Answer: $S = \bin{1111} (-1), C = 0, S_{flag} = 1, V = 0, Z = 0$} \\
\textbf{Explanation:}
This is the \textbf{Decrement $A$} operation ($A - 1$). The conditioning logic sets $Y = \bin{1111} (-1)$ and $C_{in} = 0$.
Adder computes: $\bin{0000} + \bin{1111} + 0 = \bin{1111} (-1)$.
Carries: $C_1=0, C_2=0, C_3=0, C_4=0$.
Flags: $C = C_4 = 0$. $S = s_3 = 1$. $V = C_3 \oplus C_4 = 0 \oplus 0 = 0$. $Z = 0$.
\end{quizprob}

\begin{quizprob}[Q25 $\bigstar$ VIVA-STYLE: Overflow in Subtraction]
Perform $A - B - 1$ (Subtract with borrow) on \texttt{ALU.circ} with $A = \bin{1000} (-8)$ and $B = \bin{0001} (+1)$ ($cs_2=1, cs_1=1, cs_0=1$). Determine output and flags. \\
\textbf{Answer: $S = \bin{0110} (+6), C = 1, S_{flag} = 0, V = 1, Z = 0$} \\
\textbf{Explanation:}
$Y = \overline{B} = \overline{\bin{0001}} = \bin{1110}$. $C_{in} = 0$.
Adder computes: $\bin{1000} + \bin{1110} + 0 = \bin{0110} (+6)$.
Carry into MSB: $C_3 = 0$. Carry out of MSB: $C_4 = 1$.
Flags: $C = 1$. $S = 0$. $V = C_3 \oplus C_4 = 0 \oplus 1 = 1$ (\textbf{Signed Overflow!}). $Z = 0$.
Explanation: $-8 - 1 - 1 = -10$, which falls outside $[-8, +7]$.
\end{quizprob}

\begin{quizprob}[Q26 $\bigstar$ VIVA-STYLE: Add with Carry Trace]
Given $A = \bin{0100} (+4), B = \bin{0011} (+3)$ with $cs_2=0, cs_1=0, cs_0=0$. Determine $S$ and flags. \\
\textbf{Answer: $S = \bin{1000} (-8), C = 0, S_{flag} = 1, V = 1, Z = 0$} \\
\textbf{Explanation:}
This is Add with Carry ($A + B + 1$). $Y = B = \bin{0011}$, $C_{in} = 1$.
Adder computes: $\bin{0100} + \bin{0011} + 1 = \bin{1000} (-8)$.
Carries: $C_1=1, C_2=1, C_3=1, C_4=0$.
Flags: $C = 0$. $S = 1$. $V = C_3 \oplus C_4 = 1 \oplus 0 = 1$ (Signed Overflow, $+8$ exceeds $+7$!). $Z = 0$.
\end{quizprob}

\begin{quizprob}[Q27: Bitwise XOR Tracing]
Given $A = \bin{1010}, B = \bin{1100}$ with $cs_2=0, cs_1=0, cs_0=1$. Determine $S$ and flags. \\
\textbf{Answer: $S = \bin{0110}, C = 0, S_{flag} = 0, V = 0, Z = 0$} \\
\textbf{Explanation:}
Bitwise XOR produces $1010 \oplus 1100 = 0110$. Since this is logical mode, $C = 0$ and $V = 0$. MSB is 0 $\implies S = 0$. Non-zero $\implies Z = 0$.
\end{quizprob}

\begin{quizprob}[Q28: Zero Flag Assertion in Bitwise OR]
Given $A = \bin{0000}, B = \bin{0000}$ with $cs_2=1, cs_1=1, cs_0=0$. Determine $S$ and flags. \\
\textbf{Answer: $S = \bin{0000}, C = 0, S_{flag} = 0, V = 0, Z = 1$} \\
\textbf{Explanation:}
Bitwise OR of two zeros produces $0000$. All output bits are 0, so the 4-input NOR gate asserts $Z = 1$. Logical mode forces $C = 0, V = 0$.
\end{quizprob}

\begin{quizprob}[Q29 $\bigstar$ VIVA-STYLE: Reverse Operation Inference]
In \texttt{ALU.circ}, inputs $A = \bin{0111} (+7), B = \bin{0000}$ produce $S = \bin{0110} (+6), C = 1, V = 0$. What operation was executed? \\
\textbf{Answer: Decrement $A$ ($cs_2=0, cs_1=1, cs_0=1$)} \\
\textbf{Explanation:} Result is $7 - 1 = 6$. Decrement computes $A + \bin{1111} + 0 = \bin{0111} + \bin{1111} = \bin{0110}$ with carry-out $C_4 = 1$ and $C_3 = 1 \implies V = 0$.
\end{quizprob}

\begin{quizprob}[Q30: $Y_i$ Boolean Equation Derivation]
State the minimized boolean equation for the conditioning network $Y_i$ in \texttt{ALU.circ} and explain why $Y_i = 1$ when $cs_2=0, cs_1=1$. \\
\textbf{Answer: $Y_i = \overline{cs_1} B_i + \overline{cs_2} cs_1 + cs_2 cs_1 \overline{B_i}$.} \\
\textbf{Explanation:} When $cs_2=0, cs_1=1$, the middle term $\overline{cs_2} cs_1 = 1 \cdot 1 = 1$, which forces $Y_i = 1$ regardless of $B_i$. This generates $Y = \bin{1111} = -1$ for the Decrement $A$ operation.
\end{quizprob}

\begin{quizprob}[Q31: Flag Gating Mechanism]
Explain how the circuit ensures that carry and overflow are never asserted during bitwise OR or XOR operations. \\
\textbf{Answer: By AND-gating $C_{raw}$ and $V_{raw}$ with an arithmetic mode signal.} \\
\textbf{Explanation:} The outputs of the adder's carry and overflow logic are passed through 7408 AND gates whose second input is active-high only for arithmetic control codes.
\end{quizprob}

\subsection{Category E: Floating-Point Tracing \& IEEE-754 FP16}

\begin{quizprob}[Q32 $\bigstar$ VIVA-STYLE: Floating-Point Addition Trace]
Trace the addition of $1.5$ and $0.25$ in FP16 format. Show intermediate aligned mantissas and final result. \\
\textbf{Answer: \texttt{0 01111 1100000000} (\hex{3F00})} \\
\textbf{Explanation:}
\begin{enumerate}
  \item $1.5 = 1.1_2 \times 2^0 \implies E_1 = 15 = \bin{01111}, M_1 = 1.1000000000_2$.
  \item $0.25 = 1.0_2 \times 2^{-2} \implies E_2 = 13 = \bin{01101}, M_2 = 1.0000000000_2$.
  \item $\Delta E = 15 - 13 = 2$. Right-shift $M_2$ by 2: $M_{2\_aligned} = 0.0100000000_2$.
  \item Sum mantissas: $1.1000000000 + 0.0100000000 = 1.1100000000_2$.
  \item Result is normalized; exponent remains $E = 15$.
  \item Output: $S=0, E=\bin{01111}, F=\bin{1100000000} = 1.75_{10}$.
\end{enumerate}
\end{quizprob}

\begin{quizprob}[Q33 $\bigstar$ VIVA-STYLE: Round to Nearest, Ties to Even Case]
Suppose an intermediate 14-bit mantissa after addition has $G=1, R=0, S=0$, and LSB (Bit 2) is $0$. Does the rounder round up or truncate? What if LSB was $1$? \\
\textbf{Answer: Truncates when LSB=0; Rounds up when LSB=1.} \\
\textbf{Explanation:} The rounding equation is $\text{Round\_Up} = G \cdot (R + S + \text{LSB})$. Here, $G=1$ and $R=0, S=0$, which is an \textbf{exact tie}. The rule ``round to nearest, ties to even'' rounds to the value with an even LSB ($0$). When $\text{LSB}=0$, it is already even $\implies$ truncate. When $\text{LSB}=1$, rounding up makes it even ($0$) $\implies$ round up!
\end{quizprob}

\begin{quizprob}[Q34: Carry Normalization in FPA]
When adding $15.0$ and $1.0$, why does the exponent increment from 18 to 19? \\
\textbf{Answer: Because significand addition generates a carry out ($\ge 2.0$).} \\
\textbf{Explanation:} Unaligned addition yields $1.111_2 + 0.001_2 = 10.000_2$. The normalizer shifts the significand right by 1 to $1.000_2$ and increments the exponent: $18 + 1 = 19$.
\end{quizprob}

\begin{quizprob}[Q35 $\bigstar$ VIVA-STYLE: Catastrophic Cancellation Underflow]
Explain why subtracting $A = 1.0000000001_2 \times 2^{-5}$ and $B = 1.0000000000_2 \times 2^{-5}$ triggers the underflow flag. \\
\textbf{Answer: Normalization requires a left shift of 10 bits, decrementing the biased exponent from 10 to 0 ($E \le 0$).} \\
\textbf{Explanation:} Subtraction yields $0.0000000001_2 \times 2^{-5}$. To restore the leading 1, the mantissa must be shifted left by 10 positions, requiring $E_{\text{new}} = 10 - 10 = 0$. The range check subcircuit flags $E \le 0$ as Underflow.
\end{quizprob}

\begin{quizprob}[Q36: Overflow Flag Trigger Condition]
What condition causes \texttt{range\_check} in \texttt{FPA3.circ} to assert the \texttt{overflow} flag? \\
\textbf{Answer: Final exponent $E_{\text{final}} \ge 31$ (\texttt{11111}).} \\
\textbf{Explanation:} Exponent 31 represents the upper non-representable boundary in IEEE FP16 format.
\end{quizprob}

\begin{quizprob}[Q37: Sticky Bit Calculation Rule]
If an 11-bit significand \texttt{10000000001} is right-shifted by 3 positions, what are the values of $G, R$, and $S$? \\
\textbf{Answer: $G = 0, R = 0, S = 1$.} \\
\textbf{Explanation:}
The original bits shifted out: Bit 0 was shifted 3 times. First bit out $= G = 0$. Second bit out $= R = 0$. Third bit out (bit 0 of original) $= 1$. The sticky bit $S$ OR-reduces all bits past $R$, so $S = 1$.
\end{quizprob}

\begin{quizprob}[Q38: Shift Clamping Circuit]
Why does \texttt{shift\_clamp} limit exponent differences to a maximum of 13? \\
\textbf{Answer: Because shifting any 11-bit significand right by $\ge 13$ positions shifts all bits past Guard and Round into the Sticky bit.} \\
\textbf{Explanation:} The 14-bit datapath only has 14 positions. Any shift $>13$ leaves the significand as 0 with only the Sticky bit asserted. Clamping prevents barrel shifter overflow.
\end{quizprob}

\begin{quizprob}[Q39: Role of Leading Zero Detector (LZD)]
What is the functional responsibility of the \texttt{leading\_zero\_detector} subcircuit in Stage 2? \\
\textbf{Answer: It detects the number of leading zeros in the cancellation result to control the left normalizer.} \\
\textbf{Explanation:} After subtracting opposite-sign mantissas, the result may have leading zeros ($<1.0$). The LZD priority encoder counts how many left-shifts are required to align the first non-zero bit to the implicit 1 position.
\end{quizprob}

\subsection{Category F \& G: MIPS Instruction Encoding \& Decoding}

\begin{quizprob}[Q40 $\bigstar$ HIGH PROBABILITY: Encode an R-Type Instruction]
Encode the instruction \texttt{add \$t2, \$t0, \$t1} into 16-bit machine code for the custom 4-bit MIPS processor. \\
\textbf{Answer: \hex{4123} (\texttt{0100 0001 0010 0011})} \\
\textbf{Explanation:}
Opcode \inst{add} $= \hex{4} = \bin{0100}$. $rs = \reg{\$t0} = \hex{1} = \bin{0001}$. $rt = \reg{\$t1} = \hex{2} = \bin{0010}$. $rd = \reg{\$t2} = \hex{3} = \bin{0011}$.
Word: $[\text{Opcode}][rs][rt][rd] = \texttt{0100 0001 0010 0011} = \hex{4123}$.
\end{quizprob}

\begin{quizprob}[Q41 $\bigstar$ HIGH PROBABILITY: Encode an S-Type Instruction]
Encode the instruction \texttt{sll \$t3, \$t1, 2} into 16-bit machine code. \\
\textbf{Answer: \hex{3242} (\texttt{0011 0010 0100 0010})} \\
\textbf{Explanation:}
Opcode \inst{sll} $= \hex{3} = \bin{0011}$. $rs = \reg{\$t1} = \hex{2} = \bin{0010}$. $rd = \reg{\$t3} = \hex{4} = \bin{0100}$ (bits [7:4]!). Shift amount $= 2 = \bin{0010}$ (bits [3:0]).
Word: $[\text{Opcode}][rs][rd][shamt] = \texttt{0011 0010 0100 0010} = \hex{3242}$.
\end{quizprob}

\begin{quizprob}[Q42: Decode Memory Load Instruction]
Decode the 16-bit machine code \hex{D323} into custom MIPS assembly. \\
\textbf{Answer: \texttt{lw \$t1, 3(\$t2)}} \\
\textbf{Explanation:}
Opcode \texttt{1101} (\hex{D}) $\implies$ \inst{lw}. Base reg (bits 11:8) \texttt{0011} (\hex{3}) $\implies$ \reg{\$t2}. Target reg (bits 7:4) \texttt{0010} (\hex{2}) $\implies$ \reg{\$t1}. Offset (bits 3:0) \texttt{0011} (\hex{3}) $\implies +3$. Syntax: \texttt{lw \$t1, 3(\$t2)}.
\end{quizprob}

\begin{quizprob}[Q43: Encode Hardware Stack Push]
What is the 16-bit machine code for the instruction \texttt{push \$t0}? \\
\textbf{Answer: \hex{7610} (\texttt{0111 0110 0001 0000})} \\
\textbf{Explanation:}
\inst{push} is assembled as \texttt{sw \$t0, 0(\$sp)}: Opcode \inst{sw} $= \hex{7}$, Base $\reg{\$sp} = \hex{6}$, Target $\reg{\$t0} = \hex{1}$, Offset $= 0$.
Machine code: \texttt{0111 0110 0001 0000} $= \hex{7610}$.
\end{quizprob}

\begin{quizprob}[Q44: Encode Hardware Stack Pop]
What is the 16-bit machine code for the instruction \texttt{pop \$t2}? \\
\textbf{Answer: \hex{D630} (\texttt{1101 0110 0011 0000})} \\
\textbf{Explanation:}
\inst{pop} is assembled as \texttt{lw \$t2, 0(\$sp)}: Opcode \inst{lw} $= \hex{D}$, Base $\reg{\$sp} = \hex{6}$, Target $\reg{\$t2} = \hex{3}$, Offset $= 0$.
Machine code: \texttt{1101 0110 0011 0000} $= \hex{D630}$.
\end{quizprob}

\begin{quizprob}[Q45: Decode Branch Instruction]
Decode the 16-bit machine code \hex{0121}. \\
\textbf{Answer: \texttt{beq \$t0, \$t1, 1}} \\
\textbf{Explanation:}
Opcode \texttt{0000} (\hex{0}) $\implies$ \inst{beq}. $rs = \texttt{0001} \implies \reg{\$t0}$. $rt = \texttt{0010} \implies \reg{\$t1}$. Offset $= \texttt{0001} \implies +1$.
\end{quizprob}

\begin{quizprob}[Q46: Encode Subtract Immediate]
Encode the instruction \texttt{subi \$t3, \$t3, 1}. \\
\textbf{Answer: \hex{2441} (\texttt{0010 0100 0100 0001})} \\
\textbf{Explanation:}
Opcode \inst{subi} $= \hex{2}$. $rs = \reg{\$t3} = \hex{4}$. $rt = \reg{\$t3} = \hex{4}$. Immediate $= 1 = \hex{1}$.
Word: \texttt{0010 0100 0100 0001} $= \hex{2441}$.
\end{quizprob}

\begin{quizprob}[Q47: Encode Bitwise AND Immediate]
Encode the instruction \texttt{andi \$t2, \$t2, 0}. \\
\textbf{Answer: \hex{C330} (\texttt{1100 0011 0011 0000})} \\
\textbf{Explanation:}
Opcode \inst{andi} $= \hex{C}$. $rs = \reg{\$t2} = \hex{3}$. $rt = \reg{\$t2} = \hex{3}$. Immediate $= 0 = \hex{0}$.
Word: \texttt{1100 0011 0011 0000} $= \hex{C330}$.
\end{quizprob}

\begin{quizprob}[Q48: Encode Bitwise NOR]
Encode the instruction \texttt{nor \$t2, \$t2, \$t2}. \\
\textbf{Answer: \hex{8333} (\texttt{1000 0011 0011 0011})} \\
\textbf{Explanation:}
Opcode \inst{nor} $= \hex{8}$. $rs = \hex{3}, rt = \hex{3}, rd = \hex{3}$.
Word: \texttt{1000 0011 0011 0011} $= \hex{8333}$.
\end{quizprob}

\begin{quizprob}[Q49: Encode Unconditional Jump]
Encode the instruction \texttt{j 0x1A} (jump to address 26). \\
\textbf{Answer: \hex{E1A0} (\texttt{1110 0001 1010 0000})} \\
\textbf{Explanation:}
Opcode \inst{j} $= \hex{E}$. Target Address $= \hex{1A} = \bin{0001 1010}$ (placed in bits [11:4]!). Bits [3:0] are unused (0).
Word: \texttt{1110 0001 1010 0000} $= \hex{E1A0}$.
\end{quizprob}

\begin{quizprob}[Q50: Decode Bitwise OR Register-Register]
Decode the machine code \hex{F452}. \\
\textbf{Answer: \texttt{or \$t1, \$t3, \$t4}} \\
\textbf{Explanation:}
Opcode \texttt{1111} (\hex{F}) $\implies$ \inst{or}. $rs = \texttt{0100} \implies \reg{\$t3}$. $rt = \texttt{0101} \implies \reg{\$t4}$. $rd = \texttt{0010} \implies \reg{\$t1}$.
\end{quizprob}

\begin{quizprob}[Q51: Terminal Self-Loop Encoding]
What is the machine code for the terminal self-loop inserted by the assembler (\texttt{beq \$zero, \$zero, -1})? \\
\textbf{Answer: \hex{000F} (\texttt{0000 0000 0000 1111})} \\
\textbf{Explanation:}
Opcode \inst{beq} $= \hex{0}$. $rs = \reg{\$zero} = \hex{0}$. $rt = \reg{\$zero} = \hex{0}$. Offset $-1$ in 4-bit 2's complement is \texttt{1111} (\hex{F}).
Word: \texttt{0000 0000 0000 1111} $= \hex{000F}$.
\end{quizprob}

\begin{quizprob}[Q52: Decode Bitwise OR Immediate]
Decode the machine code \hex{1114}. \\
\textbf{Answer: \texttt{ori \$t0, \$t0, 4}} \\
\textbf{Explanation:}
Opcode \texttt{0001} (\hex{1}) $\implies$ \inst{ori}. $rs = \texttt{0001} \implies \reg{\$t0}$. $rt = \texttt{0001} \implies \reg{\$t0}$. Immediate $= \texttt{0100} \implies 4$.
\end{quizprob}

\begin{quizprob}[Q53: Decode Shift Right Logical]
Decode the machine code \hex{5441}. \\
\textbf{Answer: \texttt{srl \$t3, \$t3, 1}} \\
\textbf{Explanation:}
Opcode \texttt{0101} (\hex{5}) $\implies$ \inst{srl}. $rs = \texttt{0100} \implies \reg{\$t3}$. $rd = \texttt{0100} \implies \reg{\$t3}$ (bits [7:4]). Shift amount $= \texttt{0001} \implies 1$ (bits [3:0]).
\end{quizprob}

\subsection{Category H \& I: Assembly $\leftrightarrow$ Machine Code Translation}

\begin{quizprob}[Q54: Assemble Register Initialization Block]
Translate the following assembly sequence into hexadecimal machine code:
\begin{lstlisting}[language={[x86masm]Assembler}]
addi $t1, $zero, 1
addi $t2, $zero, 3
\end{lstlisting}
\textbf{Answer: \hex{9021}, \hex{9033}} \\
\textbf{Explanation:}
Line 1: Opcode \hex{9}, rs \hex{0}, rt \hex{2}, imm \hex{1} $\implies \hex{9021}$.
Line 2: Opcode \hex{9}, rs \hex{0}, rt \hex{3}, imm \hex{3} $\implies \hex{9033}$.
\end{quizprob}

\begin{quizprob}[Q55: Assemble Store Instruction with Offset]
Assemble \texttt{sw \$t1, 3(\$t2)}. \\
\textbf{Answer: \hex{7323}} \\
\textbf{Explanation:}
Opcode \inst{sw} $= \hex{7}$. Base register \reg{\$t2} $= \hex{3}$ (bits [11:8]). Source register \reg{\$t1} $= \hex{2}$ (bits [7:4]). Offset $= 3 = \hex{3}$ (bits [3:0]). Word: \hex{7323}.
\end{quizprob}

\begin{quizprob}[Q56: Disassemble 3 Sequential ROM Words]
Disassemble the following 3 words from \texttt{code.lst}: \hex{4231}, \hex{4134}, \hex{4125}. \\
\textbf{Answer:}
\begin{itemize}
  \item \hex{4231}: \texttt{add \$t0, \$t1, \$t2}
  \item \hex{4134}: \texttt{add \$t3, \$t0, \$t2}
  \item \hex{4125}: \texttt{add \$t4, \$t0, \$t1}
\end{itemize}
\textbf{Explanation:} All three have Opcode \hex{4} (\inst{add}). Formats: $[4][rs][rt][rd]$.
\end{quizprob}

\begin{quizprob}[Q57: Disassemble Jump Instruction]
Disassemble the machine code \hex{E180}. \\
\textbf{Answer: \texttt{j 0x18}} \\
\textbf{Explanation:} Opcode \hex{E} $\implies$ \inst{j}. Target address bits [11:4] are \hex{18}.
\end{quizprob}

\begin{quizprob}[Q58 $\bigstar$ HIGH PROBABILITY: Far-Branch Machine Code Expansion Trace]
At address \hex{18}, the instruction \texttt{bneq \$t0, \$t2, label3} targets address \hex{10}. Show the resulting two machine code words generated by the assembler. \\
\textbf{Answer: \hex{0131} followed by \hex{E100}} \\
\textbf{Explanation:}
$PC = \hex{18} = 24$. Target $= \hex{10} = 16$. Offset $= 16 - 25 = -9$. Out of $[-8, +7]$!
Inverts \inst{bneq} to \inst{beq} with offset $+1$: Opcode \hex{0}, rs \hex{1}, rt \hex{3}, imm \hex{1} $\implies \hex{0131}$.
Followed by \inst{j 0x10}: Opcode \hex{E}, target \hex{10}, unused \hex{0} $\implies \hex{E100}$.
\end{quizprob}

\begin{quizprob}[Q59: Register State Tracing]
If \reg{\$t1} initially holds 1 and \reg{\$t2} holds 3, what are the contents of \reg{\$t0} after executing \hex{4231} (\texttt{add \$t0, \$t1, \$t2})? \\
\textbf{Answer: \reg{\$t0} $= 4$} \\
\textbf{Explanation:} $1 + 3 = 4$.
\end{quizprob}

\begin{quizprob}[Q60: Memory Write State Tracing]
If \reg{\$t2} holds 3 and \reg{\$t1} holds 1, what memory address is modified by \hex{7323} (\texttt{sw \$t1, 3(\$t2)}), and what value is stored? \\
\textbf{Answer: Address \hex{06} is modified; Value stored is 1.} \\
\textbf{Explanation:} Effective address $= R[\reg{\$t2}] + 3 = 3 + 3 = 6 = \hex{06}$. The 4-bit value of \reg{\$t1} (1) is written to $\text{Mem}[6]$.
\end{quizprob}

\subsection{Category J: Datapath \& Control Signal Questions}

\begin{quizprob}[Q61 $\bigstar$ VIVA-STYLE: Control Signals for \inst{subi}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{subi}. \\
\textbf{Answer: ROM Word = \hex{124}; Signals: RegWrite=1, ALUSrc=1, ALUCtrl=001 (SUB), all others 0.} \\
\textbf{Explanation:}
Writes to register $\implies \text{RegWrite}=1$. Second operand is immediate $\implies \text{ALUSrc}=1$. ALU subtracts $\implies \text{ALUCtrl}=\texttt{001}$. Destination is \reg{rt} $\implies \text{DestSel}=0$. Word: \texttt{0001 0010 0100} $= \hex{124}$.
\end{quizprob}

\begin{quizprob}[Q62 $\bigstar$ VIVA-STYLE: Control Signals for \inst{add}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{add}. \\
\textbf{Answer: ROM Word = \hex{102}; Signals: RegWrite=1, ALUCtrl=000 (ADD), DestSel=1, all others 0.} \\
\textbf{Explanation:}
Writes to register $\implies \text{RegWrite}=1$. Operands from registers $\implies \text{ALUSrc}=0$. ALU adds $\implies \text{ALUCtrl}=\texttt{000}$. Destination is \reg{rd} (field 3) $\implies \text{DestSel}=1$. Word: \texttt{0001 0000 0010} $= \hex{102}$.
\end{quizprob}

\begin{quizprob}[Q63 $\bigstar$ VIVA-STYLE: Control Signals for \inst{lw}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{lw}. \\
\textbf{Answer: ROM Word = \hex{181}; Signals: RegWrite=1, MemRead=1, ALUCtrl=000 (ADD), MemToReg=1, all others 0.} \\
\textbf{Explanation:}
Reads memory $\implies \text{MemRead}=1$. Destination written from memory $\implies \text{MemToReg}=1$. Updates register $\implies \text{RegWrite}=1$. ALU computes effective address using addition $\implies \text{ALUCtrl}=\texttt{000}$. Word: \texttt{0001 1000 0001} $= \hex{181}$.
\end{quizprob}

\begin{quizprob}[Q64: Control Signals for \inst{beq}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{beq}. \\
\textbf{Answer: ROM Word = \hex{804}; Signals: Branch=1, ALUCtrl=001 (SUB), all others 0.} \\
\textbf{Explanation:}
Branch enabled $\implies \text{Branch}=1$. Not a bneq $\implies \text{BranchNE}=0$. ALU subtracts operands to test equality $\implies \text{ALUCtrl}=\texttt{001}$. No registers or memory modified. Word: \texttt{1000 0000 0100} $= \hex{804}$.
\end{quizprob}

\begin{quizprob}[Q65: Control Signals for \inst{bneq}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{bneq}. \\
\textbf{Answer: ROM Word = \hex{C04}; Signals: Branch=1, BranchNE=1, ALUCtrl=001 (SUB), all others 0.} \\
\textbf{Explanation:}
$\text{Branch}=1, \text{BranchNE}=1$. ALU subtracts $\implies \text{ALUCtrl}=\texttt{001}$. Word: \texttt{1100 0000 0100} $= \hex{C04}$.
\end{quizprob}

\begin{quizprob}[Q66: Control Signals for \inst{j}]
Determine all 10 control signals and the 12-bit hex control word for instruction \inst{j}. \\
\textbf{Answer: ROM Word = \hex{200}; Signals: Jump=1, all others 0.} \\
\textbf{Explanation:}
Only \texttt{Jump} (bit 9) is asserted. Word: \texttt{0010 0000 0000} $= \hex{200}$.
\end{quizprob}

\begin{quizprob}[Q67: Reverse Inference from Control Word \hex{114}]
A control word in the processor is observed to be \hex{114}. Which instruction is executing? \\
\textbf{Answer: \inst{sll} (Shift Left Logical)} \\
\textbf{Explanation:}
$\hex{114} = \bin{0001 0001 0100} \implies \text{RegWrite}=1, \text{ALUCtrl}=\texttt{101}$ (SLL).
\end{quizprob}

\begin{quizprob}[Q68: Reverse Inference from Control Word \hex{10A}]
A control word in the processor is observed to be \hex{10A}. Which instruction is executing? \\
\textbf{Answer: \inst{and} (Bitwise AND Register-Register)} \\
\textbf{Explanation:}
$\hex{10A} = \bin{0001 0000 1010} \implies \text{RegWrite}=1, \text{DestSel}=1, \text{ALUCtrl}=\texttt{010}$ (AND).
\end{quizprob}

\begin{quizprob}[Q69: Single-Signal Change Between \inst{add} and \inst{sub}]
Which control bit(s) change between \inst{add} and \inst{sub}? \\
\textbf{Answer: Only \texttt{ALUCtrl[0]} changes (from 0 to 1).} \\
\textbf{Explanation:} \inst{add} has $\text{ALUCtrl}=\texttt{000}$ (word \hex{102}); \inst{sub} has $\text{ALUCtrl}=\texttt{001}$ (word \hex{106}). All other 9 control signals are identical.
\end{quizprob}

\begin{quizprob}[Q70: Single-Signal Change Between \inst{beq} and \inst{bneq}]
Which control bit(s) change between \inst{beq} and \inst{bneq}? \\
\textbf{Answer: Only \texttt{BranchNE} (bit 10) changes (from 0 to 1).} \\
\textbf{Explanation:} \inst{beq} has word \hex{804}; \inst{bneq} has word \hex{C04}. The only difference is bit 10 (\texttt{BranchNE}).
\end{quizprob}

\subsection{Category K: Circuit Tracing \& Subcircuits}

\begin{quizprob}[Q71: Role of \texttt{DestSel} Multiplexer]
In \texttt{DATAPATH\_SELECT}, what are the two inputs to the destination register multiplexer, and what does \texttt{DestSel} select? \\
\textbf{Answer: Inputs are \texttt{RegisterField2} (bits [7:4]) and \texttt{RegisterField3} (bits [3:0]).} \\
\textbf{Explanation:} When $\text{DestSel}=1$, it selects field 3 (\reg{rd} for R-type). When $\text{DestSel}=0$, it selects field 2 (\reg{rt} for I-type and \reg{rd} for S-type).
\end{quizprob}

\begin{quizprob}[Q72: Branch Condition Generation Circuit]
In \texttt{BRANCH\_JUMP\_UNIT}, write the exact logic gate expression that decides whether a conditional branch is taken. \\
\textbf{Answer: $\text{BranchTaken} = \text{Branch} \land (\text{Zero} \oplus \text{BranchNE})$} \\
\textbf{Explanation:} A 2-input XOR gate compares \texttt{Zero} and \texttt{BranchNE}. The output is ANDed with \texttt{Branch}.
\end{quizprob}

\begin{quizprob}[Q73: Effective Address Computation]
In \texttt{ADDRESS\_UNIT}, how is the 8-bit memory address calculated from 4-bit inputs? \\
\textbf{Answer: $\text{EffectiveAddress} = \text{ZeroExt}(R[\text{base}]) + \text{SignExt}(\text{offset})$} \\
\textbf{Explanation:} The 4-bit base register is zero-extended to 8 bits; the 4-bit offset is sign-extended to 8 bits. An 8-bit adder adds them together.
\end{quizprob}

\begin{quizprob}[Q74: Hardware Stack Interception in \texttt{MEMORY\_UNIT}]
How does the processor distinguish between a regular \inst{sw} to memory and a \inst{push} to the stack? \\
\textbf{Answer: By checking if the base register field equals \texttt{0110} (\reg{\$sp}).} \\
\textbf{Explanation:} \texttt{MEMORY\_UNIT} includes a comparator checking for base code \texttt{0110}. If matched, the memory address is driven by the internal Stack Pointer counter rather than \texttt{ADDRESS\_UNIT}, and the counter is auto-decremented or auto-incremented.
\end{quizprob}

\begin{quizprob}[Q75: \texttt{PCSource} Multiplexing in \texttt{FETCH\_UNIT}]
What values can \texttt{PCSource[1:0]} take, and what next-PC address does each select? \\
\textbf{Answer: \texttt{00} selects $PC+1$; \texttt{01} selects \texttt{BranchTarget}; \texttt{10} selects \texttt{JumpTarget}.} \\
\textbf{Explanation:} In \texttt{BRANCH\_JUMP\_UNIT}, bit 0 of \texttt{PCSource} is \texttt{BranchTaken}, and bit 1 is \texttt{Jump}. The 4:1 multiplexer in \texttt{FETCH\_UNIT} routes the selected address to the Program Counter.
\end{quizprob}

\subsection{Category L: Debugging \& Error Identification}

\begin{quizprob}[Q76 $\bigstar$ HIGH PROBABILITY: Missing \reg{\$ra} Save in Recursion]
A student implements \texttt{splitScore} in 32-bit MIPS but forgets to execute \texttt{sw \$ra, 20(\$sp)}. What symptom occurs when running the code in MARS? \\
\textbf{Answer: Infinite loop upon returning from the first recursive call.} \\
\textbf{Explanation:} The child call \texttt{jal splitScore} overwrites \reg{\$ra} with the address inside the caller. When the child returns, \reg{\$ra} points back into the recursive call block rather than the original caller, causing infinite execution.
\end{quizprob}

\begin{quizprob}[Q77: Out-of-Range Branch Offset]
What happens in the custom MIPS assembler if a branch label requires an offset of $+9$ and far-branch expansion is disabled? \\
\textbf{Answer: AssemblerError: offset does not fit signed 4-bit range -8..7.} \\
\textbf{Explanation:} A 4-bit signed integer can only represent up to $+7$. Offset $+9$ overflows the field.
\end{quizprob}

\begin{quizprob}[Q78: Writing to \reg{\$zero} Bug]
An assembly program executes \texttt{addi \$zero, \$zero, 5}. What is the value of \reg{\$zero} after this instruction? \\
\textbf{Answer: 0 (unchanged).} \\
\textbf{Explanation:} Register \reg{\$zero} is hardwired to 0. Any write to register index 0 is permanently ignored by the register file.
\end{quizprob}

\begin{quizprob}[Q79: Word vs. Byte Addressing Error]
A student converts a 32-bit MIPS branch calculation to the 4-bit custom processor and multiplies the offset by 4. Why does the program jump to an incorrect instruction? \\
\textbf{Answer: Because instruction memory in 4-bit MIPS is word-addressed, not byte-addressed.} \\
\textbf{Explanation:} In 4-bit MIPS, each instruction address corresponds to 1 full 16-bit word. Instructions advance by $+1$. Multiplying the offset by 4 overshoots the target address by $4\times$.
\end{quizprob}

\begin{quizprob}[Q80: Forgetting to Restore Argument Registers]
In a recursive MIPS function, procedure calls modify \reg{\$a1} to pass $mid$. If the caller attempts to access the original $low$ after the call without reloading it from the stack, what bug occurs? \\
\textbf{Answer: The caller reads the clobbered value of $mid$ instead of original $low$, causing corrupt recursive bounds.} \\
\textbf{Explanation:} Argument registers \reg{\$a0--\$a3} are caller-saved and are modified by callee functions. They must be reloaded using \texttt{lw} from the stack before subsequent use.
\end{quizprob}
'''
"""

with open("notes_generator/sec10_question_bank.py", "w", encoding="utf-8") as f:
    f.write(content)
print("Successfully generated 75 questions in sec10_question_bank.py")
