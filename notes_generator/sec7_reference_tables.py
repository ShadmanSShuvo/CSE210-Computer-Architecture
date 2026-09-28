SEC7_REFERENCE_TABLES = r"""
\section{Master Reference Tables}

\subsection{Binary, Hexadecimal \& Powers of Two Cheat Sheet}

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{c c c c c p{6.5cm}}
\toprule
$n$ & $2^n$ (Dec) & Hex & 4-Bit 2's Comp & 8-Bit 2's Comp & \textbf{Architectural Significance} \\
\midrule
0  & 1      & \hex{01} & $+1$ & $+1$ & Increment step / LSB \\
1  & 2      & \hex{02} & $+2$ & $+2$ & Word offset factor in 16-bit systems \\
2  & 4      & \hex{04} & $+4$ & $+4$ & Word byte-size in 32-bit MIPS (\texttt{sll \$reg, 2}) \\
3  & 8      & \hex{08} & $-8$ (Min) & $+8$ & Minimum 4-bit signed 2's complement number \\
4  & 16     & \hex{10} & -- & $+16$ & 4-bit unsigned maximum $+1$ / Nibble width \\
5  & 32     & \hex{20} & -- & $+32$ & Number of 32-bit MIPS registers \\
7  & 128    & \hex{80} & -- & $-128$ (Min) & Minimum 8-bit signed 2's complement number \\
8  & 256    & \hex{100} & -- & -- & 8-bit Address Space (\hex{00} to \hex{FF}) in 4-bit MIPS \\
10 & 1,024  & \hex{400} & -- & -- & Number of FP16 fraction combinations ($2^{10}$) \\
15 & 32,768 & \hex{8000}& -- & -- & FP16 Exponent Bias ($2^{5-1}-1 = 15$) \\
16 & 65,536 & \hex{10000}& -- & -- & 16-bit instruction word space ($2^{16}$) \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Custom 4-Bit MIPS Complete Microcode ROM Table}

\begin{table}[h!]
\centering
\scriptsize
\setlength{\tabcolsep}{2.2pt}
\begin{tabularx}{\textwidth}{l c c c c c c c c c c c c}
\toprule
\textbf{Instr} & \textbf{Opcode} & \textbf{ROM Word} & \textbf{Branch} & \textbf{BranchNE} & \textbf{Jump} & \textbf{RegWrite} & \textbf{MemRead} & \textbf{MemWrite} & \textbf{ALUSrc} & \textbf{ALUCtrl} & \textbf{DestSel} & \textbf{MemToReg} \\
& & (Hex) & [11] & [10] & [9] & [8] & [7] & [6] & [5] & [4:2] & [1] & [0] \\
\midrule
\inst{beq}  & \hex{0} & \hex{804} & 1 & 0 & 0 & 0 & 0 & 0 & 0 & \texttt{001} (SUB) & 0 & 0 \\
\inst{ori}  & \hex{1} & \hex{12C} & 0 & 0 & 0 & 1 & 0 & 0 & 1 & \texttt{011} (OR)  & 0 & 0 \\
\inst{subi} & \hex{2} & \hex{124} & 0 & 0 & 0 & 1 & 0 & 0 & 1 & \texttt{001} (SUB) & 0 & 0 \\
\inst{sll}  & \hex{3} & \hex{114} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{101} (SLL) & 0 & 0 \\
\inst{add}  & \hex{4} & \hex{102} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{000} (ADD) & 1 & 0 \\
\inst{srl}  & \hex{5} & \hex{118} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{110} (SRL) & 0 & 0 \\
\inst{and}  & \hex{6} & \hex{10A} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{010} (AND) & 1 & 0 \\
\inst{sw}   & \hex{7} & \hex{040} & 0 & 0 & 0 & 0 & 0 & 1 & 0 & \texttt{000} (ADD) & 0 & 0 \\
\inst{nor}  & \hex{8} & \hex{112} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{100} (NOR) & 1 & 0 \\
\inst{addi} & \hex{9} & \hex{120} & 0 & 0 & 0 & 1 & 0 & 0 & 1 & \texttt{000} (ADD) & 0 & 0 \\
\inst{bneq} & \hex{A} & \hex{C04} & 1 & 1 & 0 & 0 & 0 & 0 & 0 & \texttt{001} (SUB) & 0 & 0 \\
\inst{sub}  & \hex{B} & \hex{106} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{001} (SUB) & 1 & 0 \\
\inst{andi} & \hex{C} & \hex{128} & 0 & 0 & 0 & 1 & 0 & 0 & 1 & \texttt{010} (AND) & 0 & 0 \\
\inst{lw}   & \hex{D} & \hex{181} & 0 & 0 & 0 & 1 & 1 & 0 & 0 & \texttt{000} (ADD) & 0 & 1 \\
\inst{j}    & \hex{E} & \hex{200} & 0 & 0 & 1 & 0 & 0 & 0 & 0 & \texttt{000} (ADD) & 0 & 0 \\
\inst{or}   & \hex{F} & \hex{10E} & 0 & 0 & 0 & 1 & 0 & 0 & 0 & \texttt{011} (OR)  & 1 & 0 \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Standard 32-Bit MIPS Register Calling Conventions (MIPS Online)}

\begin{table}[h!]
\centering
\small
\setlength{\tabcolsep}{3.5pt}
\begin{tabularx}{\textwidth}{c c c l X}
\toprule
\textbf{Register Name} & \textbf{Number} & \textbf{Preserved by Callee?} & \textbf{Conventional Purpose} & \textbf{Exam Trap / Usage Rule} \\
\midrule
\reg{\$zero} & 0 & N/A & Constant 0 & Hardwired; cannot be modified. \\
\reg{\$at}   & 1 & No & Assembler Temporary & Used by pseudo-instructions; avoid using in user code. \\
\reg{\$v0--\$v1} & 2--3 & No & Function Return Values & \reg{\$v0} returns result; \reg{\$v0=10} exit syscall. \\
\reg{\$a0--\$a3} & 4--7 & No & Function Arguments & Passed to functions; must be saved if reused after \inst{jal}! \\
\reg{\$t0--\$t7} & 8--15 & No & Temporary (Caller-Saved) & Can be freely clobbered by child calls; save before \inst{jal}! \\
\reg{\$s0--\$s7} & 16--23 & \textbf{Yes (Callee-Saved)} & Saved Registers & Must be pushed to stack before use and restored before return. \\
\reg{\$t8--\$t9} & 24--25 & No & More Temporaries & Caller-saved. \\
\reg{\$k0--\$k1} & 26--27 & N/A & OS Kernel Reserved & Never touch in user programs. \\
\reg{\$gp}   & 28 & Yes & Global Pointer & Points to static data. \\
\reg{\$sp}   & 29 & \textbf{Yes} & Stack Pointer & Points to top of stack; grows down; align to 4/8 bytes. \\
\reg{\$fp}   & 30 & \textbf{Yes} & Frame Pointer & Optional frame base pointer. \\
\reg{\$ra}   & 31 & \textbf{Yes} & Return Address & \textbf{CRITICAL:} Overwritten by \inst{jal}; MUST be saved in recursion! \\
\bottomrule
\end{tabularx}
\end{table}
"""
