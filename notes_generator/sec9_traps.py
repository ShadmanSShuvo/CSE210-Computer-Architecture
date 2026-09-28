SEC9_TRAPS = r"""
\section{Common Mistakes \& High-Yield Pitfalls}

\begin{quiztrapbox}[Top 12 Most Dangerous Quiz Pitfalls]
\begin{enumerate}
  \item \textbf{Confusing Carry ($C$) with Signed Overflow ($V$):} Carry is an \textbf{unsigned concept} ($A+B \ge 2^n$); Overflow is a \textbf{signed 2's complement concept} (two positives produce negative or two negatives produce positive). A calculation like $(-3) + (+5) = +2$ has $C=1$ but $V=0$!
  \item \textbf{Flags in Logical Operations:} In \texttt{ALU.circ}, $C$ and $V$ are \textbf{forced to 0} during XOR and OR operations. Only $S$ (MSB) and $Z$ (all zeros) can be asserted.
  \item \textbf{Subtract with Borrow ($A - B - 1$) vs. Standard Subtract ($A - B$):} Standard subtraction requires $C_{in} = 1$ ($A + \overline{B} + 1$). Subtract with Borrow in Assignment 1 uses $C_{in} = 0$ ($A + \overline{B} + 0$).
  \item \textbf{Forgetting the Implicit 1 in Floating Point:} Never add raw fraction fields! You must unpack $F$ into $1.F$ (an 11-bit significand) before exponent alignment!
  \item \textbf{Sticky Bit Is Cumulative:} The sticky bit is NOT just the last bit shifted off. It is the logical OR of \textbf{all} bits shifted off past the Round bit. Once it becomes 1, it stays 1!
  \item \textbf{FP16 Exponent Bias Is 15, NOT 127:} In 16-bit half precision, the exponent is 5 bits, so Bias $= 2^{5-1} - 1 = 15$.
  \item \textbf{RNE Rounding Ties-to-Even:} When $G=1, R=0, S=0$, it is an exact tie. Do NOT always round up! Check the LSB (Bit 2). Round up only if LSB is 1 (odd) to make it even!
  \item \textbf{Branch Offset Is Relative to $PC+1$:} In 4-bit MIPS, $\text{Offset} = \text{Target} - (PC + 1)$, NOT $\text{Target} - PC$.
  \item \textbf{No Word Alignment Shift in 4-Bit MIPS:} In 32-bit MIPS, branch offsets are multiplied by 4 ($\ll 2$). In our 4-bit MIPS, memory is \textbf{word-addressed}, so offsets advance by 1 instruction per unit. Do NOT multiply by 4!
  \item \textbf{Far-Branch Inversion:} A far \inst{beq} expands to \inst{bneq} jumping $+1$ over an unconditional \inst{j}. A far \inst{bneq} expands to \inst{beq} jumping $+1$ over \inst{j}.
  \item \textbf{Hardware Stack Auto-Update:} In 4-bit MIPS, \inst{push} and \inst{pop} automatically update the stack pointer register. Do NOT attempt to insert manual \inst{subi \$sp, 1} or \inst{addi \$sp, 1} instructions!
  \item \textbf{Overwriting \reg{\$ra} in MIPS Online Recursion:} Every recursive procedure in standard 32-bit MIPS must save \reg{\$ra} on the stack before any \inst{jal} call. Otherwise, the recursive call clobbers the return address, causing an infinite loop upon return!
\end{enumerate}
\end{quiztrapbox}
"""
