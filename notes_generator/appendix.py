APPENDIX = r"""
\appendix
\section{Important Assignment Files Manifest}

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l p{4.2cm} X}
\toprule
\textbf{Assignment} & \textbf{Key Files in Repository} & \textbf{Content \& Primary Exam Relevance} \\
\midrule
\textbf{ALU} & \texttt{Assignment-1-ALU/ALU.circ} & Complete Logisim circuit for 4-bit ALU with 74xx ICs and status flag gates. \\
& \texttt{January\_2026\_CSE\_210\_...pdf} & Assignment 1 specification detailing Section A1 Group 1 operations. \\
& \texttt{Assignment-1-ALU/README.md} & IC manifest, K-map minimizations, and operation truth tables. \\
\midrule
\textbf{FPA} & \texttt{Assignment-2-FPA/FPA3.circ} & Logisim circuit with 18 submodules for 16-bit Floating Point Adder. \\
& \texttt{CSE210\_Assignment2.pdf} & FP16 format specifications (1 sign, 5 exponent, 10 fraction). \\
& \texttt{CSE210\_Assignment2testcases.pdf} & 5 canonical test cases covering normal sum, overflow, rounding, underflow. \\
& \texttt{FPA\_BlockDiagram.pdf} & 3-stage hardware pipeline block diagram and submodule interconnects. \\
\midrule
\textbf{MIPS} & \texttt{Assignment-3-MIPS/MIPS.circ} & Full 4-bit MIPS processor circuit with 12-bit Control ROM and submodules. \\
& \texttt{mips4\_assembler.py} & Python 2-pass assembler with far-branch expansion and hex generator. \\
& \texttt{code.asm} / \texttt{code.lst} & Comprehensive ISA validation program testing all 16 instructions and stack. \\
& \texttt{program.asm} / \texttt{program.lst} & Quick-start demo program. \\
& \texttt{Jan\_2026\_CSE\_210\_MIPS.pdf} & Assignment 3 specification and group opcode sequence mapping. \\
\midrule
\textbf{Online} & \texttt{MIPS-Online/MIPS\_Online.pdf} & Exam question sheet containing Sections A, B, and C recursive functions. \\
& \texttt{MIPS-Online/README.md} & Complete 32-bit MIPS assembly solutions and recursion notes. \\
\bottomrule
\end{tabularx}
\end{table}

\section{Course-Specific Terminology \& Acronyms}

\begin{itemize}
  \item \textbf{GPR:} General Purpose Register (\reg{\$zero}, \reg{\$t0}--\reg{\$t4} in 4-bit MIPS; \reg{\$s0}--\reg{\$s7}, \reg{\$t0}--\reg{\$t9} in 32-bit MIPS).
  \item \textbf{LZD:} Leading Zero Detector (priority encoder used in Stage 2 of FPA to count zeros after cancellation).
  \item \textbf{RNE:} Round to Nearest, Ties to Even (standard IEEE-754 rounding mode implemented in Assignment 2).
  \item \textbf{SSI / MSI:} Small-Scale Integration (gates: 7404, 7408, 7432, 7486) / Medium-Scale Integration (multiplexers: 74157, adders: 74283).
  \item \textbf{Far Branch:} A conditional branch whose target address exceeds the 4-bit signed displacement range $[-8, +7]$.
\end{itemize}

\section{Complete MIPS Instruction Hex \& Control Lookup Card}

\begin{table}[h!]
\centering
\footnotesize
\setlength{\tabcolsep}{3.2pt}
\begin{tabularx}{\textwidth}{l c c X c c c c c c c}
\toprule
\textbf{Instruction} & \textbf{Opcode} & \textbf{Type} & \textbf{Syntax Example} & \textbf{Branch} & \textbf{Jump} & \textbf{RegWr} & \textbf{MemRd} & \textbf{MemWr} & \textbf{ALUSrc} & \textbf{MemToReg} \\
\midrule
\inst{beq}  & \hex{0} & I & \texttt{beq \$t0, \$t1, label} & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
\inst{ori}  & \hex{1} & I & \texttt{ori \$t0, \$t1, 4}     & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
\inst{subi} & \hex{2} & I & \texttt{subi \$t0, \$t1, 1}    & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
\inst{sll}  & \hex{3} & S & \texttt{sll \$t0, \$t1, 2}     & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{add}  & \hex{4} & R & \texttt{add \$t0, \$t1, \$t2}  & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{srl}  & \hex{5} & S & \texttt{srl \$t0, \$t1, 1}     & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{and}  & \hex{6} & R & \texttt{and \$t0, \$t1, \$t2}  & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{sw}   & \hex{7} & I & \texttt{sw \$t0, 3(\$t1)}      & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\
\inst{nor}  & \hex{8} & R & \texttt{nor \$t0, \$t1, \$t2}  & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{addi} & \hex{9} & I & \texttt{addi \$t0, \$zero, 1}  & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
\inst{bneq} & \hex{A} & I & \texttt{bneq \$t0, \$t1, label}& 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
\inst{sub}  & \hex{B} & R & \texttt{sub \$t0, \$t1, \$t2}  & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\inst{andi} & \hex{C} & I & \texttt{andi \$t0, \$t1, 0}    & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
\inst{lw}   & \hex{D} & I & \texttt{lw \$t0, 3(\$t1)}      & 0 & 0 & 1 & 1 & 0 & 0 & 1 \\
\inst{j}    & \hex{E} & J & \texttt{j label}               & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\
\inst{or}   & \hex{F} & R & \texttt{or \$t0, \$t1, \$t2}   & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
\bottomrule
\end{tabularx}
\end{table}

\end{document}
"""
