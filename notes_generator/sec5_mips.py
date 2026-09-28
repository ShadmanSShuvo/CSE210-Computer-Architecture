SEC5_MIPS = r"""
\section{Assignment 3 — Custom 4-Bit Microprogrammed MIPS Processor}

\subsection{Architecture Overview \& System Specifications}

Assignment 3 implements a modified, reduced 4-bit MIPS processor simulated in Logisim-Evolution and supported by a custom two-pass Python assembler:
\begin{itemize}
  \item \textbf{Data Bus Width:} 4 bits (ALU, GPR registers, and memory words are 4 bits wide).
  \item \textbf{Address Bus Width:} 8 bits (addresses 256 locations: \hex{00} to \hex{FF}).
  \item \textbf{Instruction Word Length:} 16 bits fixed-width.
  \item \textbf{Instruction Memory:} 256-word Logisim ROM (holds 16-bit machine instructions).
  \item \textbf{Data / Stack Memory:} 256-byte RAM. General data addresses occupy \hex{00}--\hex{EF}; stack grows downward from \hex{FF}.
  \item \textbf{Control Unit Paradigm:} \textbf{Microprogrammed Control}. A $16 \times 12$-bit Control ROM decodes the 4-bit Opcode directly into 10 control signals.
\end{itemize}

\subsection{Register File Architecture}

The processor includes 6 General Purpose Registers (GPRs) and 1 dedicated hardware stack code:

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{c c c l p{7.5cm}}
\toprule
\textbf{Register} & \textbf{Code (Bin)} & \textbf{Code (Hex)} & \textbf{Bit Width} & \textbf{Architectural Role \& Usage} \\
\midrule
\reg{\$zero} & \texttt{0000} & \hex{0} & 4 bits & Hardwired constant 0; writes are discarded. \\
\reg{\$t0}   & \texttt{0001} & \hex{1} & 4 bits & Temporary register 0. \\
\reg{\$t1}   & \texttt{0010} & \hex{2} & 4 bits & Temporary register 1. \\
\reg{\$t2}   & \texttt{0011} & \hex{3} & 4 bits & Temporary register 2. \\
\reg{\$t3}   & \texttt{0100} & \hex{4} & 4 bits & Temporary register 3. \\
\reg{\$t4}   & \texttt{0101} & \hex{5} & 4 bits & Temporary register 4. \\
\reg{\$sp}   & \texttt{0110} & \hex{6} & 8 bits (internal) & Dedicated Hardware Stack Pointer code (used by push/pop). \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Instruction Formats (16-Bit Fixed Width)}

\begin{center}
\begin{tikzpicture}[scale=0.85, every node/.style={transform shape}]
  % R-Type
  \node[left, font=\bfseries\small] at (0, 3.4) {R-Type:};
  \draw[thick, fill=blue!15] (0,3.0) rectangle (3.0,3.8) node[pos=0.5] {\textbf{Opcode [15:12]}};
  \draw[thick, fill=green!15] (3.0,3.0) rectangle (6.0,3.8) node[pos=0.5] {\textbf{rs [11:8]}};
  \draw[thick, fill=yellow!15] (6.0,3.0) rectangle (9.0,3.8) node[pos=0.5] {\textbf{rt [7:4]}};
  \draw[thick, fill=red!15] (9.0,3.0) rectangle (12.0,3.8) node[pos=0.5] {\textbf{rd [3:0]}};

  % S-Type
  \node[left, font=\bfseries\small] at (0, 2.2) {S-Type:};
  \draw[thick, fill=blue!15] (0,1.8) rectangle (3.0,2.6) node[pos=0.5] {\textbf{Opcode [15:12]}};
  \draw[thick, fill=green!15] (3.0,1.8) rectangle (6.0,2.6) node[pos=0.5] {\textbf{rs [11:8]}};
  \draw[thick, fill=red!15] (6.0,1.8) rectangle (9.0,2.6) node[pos=0.5] {\textbf{rd [7:4]}};
  \draw[thick, fill=orange!15] (9.0,1.8) rectangle (12.0,2.6) node[pos=0.5] {\textbf{shamt [3:0]}};

  % I-Type
  \node[left, font=\bfseries\small] at (0, 1.0) {I-Type:};
  \draw[thick, fill=blue!15] (0,0.6) rectangle (3.0,1.4) node[pos=0.5] {\textbf{Opcode [15:12]}};
  \draw[thick, fill=green!15] (3.0,0.6) rectangle (6.0,1.4) node[pos=0.5] {\textbf{rs [11:8]}};
  \draw[thick, fill=yellow!15] (6.0,0.6) rectangle (9.0,1.4) node[pos=0.5] {\textbf{rt / rd [7:4]}};
  \draw[thick, fill=purple!15] (9.0,0.6) rectangle (12.0,1.4) node[pos=0.5] {\textbf{Immediate / Offset [3:0]}};

  % J-Type
  \node[left, font=\bfseries\small] at (0, -0.2) {J-Type:};
  \draw[thick, fill=blue!15] (0,-0.6) rectangle (3.0,0.2) node[pos=0.5] {\textbf{Opcode [15:12]}};
  \draw[thick, fill=cyan!15] (3.0,-0.6) rectangle (9.0,0.2) node[pos=0.5] {\textbf{Target Jump Address [11:4] (8 bits)}};
  \draw[thick, fill=gray!20] (9.0,-0.6) rectangle (12.0,0.2) node[pos=0.5] {\textbf{Unused [3:0] (0000)}};
\end{tikzpicture}
\end{center}

\begin{formulabox}[Field Definitions Across Instruction Formats]
\begin{enumerate}
  \item \textbf{R-Type (Register-Register):} Used by \inst{add}, \inst{sub}, \inst{and}, \inst{or}, \inst{nor}.
    \[
    R[rd] \leftarrow R[rs] \;\text{op}\; R[rt]
    \]
  \item \textbf{S-Type (Shift):} Used by \inst{sll}, \inst{srl}. Notice destination register \reg{rd} is placed in bits [7:4]!
    \[
    R[rd] \leftarrow R[rs] \ll \text{shamt} \quad\text{or}\quad R[rd] \leftarrow R[rs] \gg \text{shamt}
    \]
  \item \textbf{I-Type (Immediate / Memory / Branch):}
    \begin{itemize}
      \item Arithmetic/Logic (\inst{addi}, \inst{subi}, \inst{andi}, \inst{ori}): $R[rt] \leftarrow R[rs] \;\text{op}\; \text{Imm}$.
      \item Memory (\inst{lw}, \inst{sw}): Effective Address $= \text{ZeroExt}(R[rs]) + \text{SignExt}(\text{offset})$.
      \item Branch (\inst{beq}, \inst{bneq}): If condition met, $PC \leftarrow (PC + 1) + \text{SignExt}(\text{offset})$.
    \end{itemize}
  \item \textbf{J-Type (Unconditional Jump):} Used by \inst{j}. $PC \leftarrow \text{Target}[11:4]$. Bits [3:0] are unused (padded with 0).
\end{enumerate}
\end{formulabox}

\subsection{Instruction Set \& Group 3 Opcode Mapping}

From the course specification, the 16 instructions correspond to the group sequence \textbf{N H D I A J E M K B O C F L P G} (Section A1, Group 3):

\begin{table}[h!]
\centering
\small
\setlength{\tabcolsep}{3pt}
\begin{tabularx}{\textwidth}{c c c c l l X}
\toprule
\textbf{Mnemonic} & \textbf{Opcode (Hex)} & \textbf{Opcode (Bin)} & \textbf{Format} & \textbf{Syntax} & \textbf{RTL Operation} & \textbf{ALU Operation} \\
\midrule
\inst{beq}  & \hex{0} & \texttt{0000} & I-Type & \texttt{beq \$rs, \$rt, offset} & if ($R[rs] == R[rt]$) $PC \leftarrow PC + 1 + \text{off}$ & Subtract ($R[rs] - R[rt]$) \\
\inst{ori}  & \hex{1} & \texttt{0001} & I-Type & \texttt{ori \$rt, \$rs, imm}    & $R[rt] \leftarrow R[rs] \lor \text{imm}$ & Bitwise OR \\
\inst{subi} & \hex{2} & \texttt{0010} & I-Type & \texttt{subi \$rt, \$rs, imm}   & $R[rt] \leftarrow R[rs] - \text{imm}$ & Subtract \\
\inst{sll}  & \hex{3} & \texttt{0011} & S-Type & \texttt{sll \$rd, \$rs, shamt}  & $R[rd] \leftarrow R[rs] \ll \text{shamt}$ & Shift Left Logical \\
\inst{add}  & \hex{4} & \texttt{0100} & R-Type & \texttt{add \$rd, \$rs, \$rt}   & $R[rd] \leftarrow R[rs] + R[rt]$ & Add \\
\inst{srl}  & \hex{5} & \texttt{0101} & S-Type & \texttt{srl \$rd, \$rs, shamt}  & $R[rd] \leftarrow R[rs] \gg \text{shamt}$ & Shift Right Logical \\
\inst{and}  & \hex{6} & \texttt{0110} & R-Type & \texttt{and \$rd, \$rs, \$rt}   & $R[rd] \leftarrow R[rs] \land R[rt]$ & Bitwise AND \\
\inst{sw}   & \hex{7} & \texttt{0111} & I-Type & \texttt{sw \$rt, offset(\$rs)}  & $\text{Mem}[R[rs]+\text{off}] \leftarrow R[rt]$ & Add (Address calc) \\
\inst{nor}  & \hex{8} & \texttt{1000} & R-Type & \texttt{nor \$rd, \$rs, \$rt}   & $R[rd] \leftarrow \overline{R[rs] \lor R[rt]}$ & Bitwise NOR \\
\inst{addi} & \hex{9} & \texttt{1001} & I-Type & \texttt{addi \$rt, \$rs, imm}   & $R[rt] \leftarrow R[rs] + \text{imm}$ & Add \\
\inst{bneq} & \hex{A} & \texttt{1010} & I-Type & \texttt{bneq \$rs, \$rt, offset}& if ($R[rs] \neq R[rt]$) $PC \leftarrow PC + 1 + \text{off}$ & Subtract ($R[rs] - R[rt]$) \\
\inst{sub}  & \hex{B} & \texttt{1011} & R-Type & \texttt{sub \$rd, \$rs, \$rt}   & $R[rd] \leftarrow R[rs] - R[rt]$ & Subtract \\
\inst{andi} & \hex{C} & \texttt{1100} & I-Type & \texttt{andi \$rt, \$rs, imm}   & $R[rt] \leftarrow R[rs] \land \text{imm}$ & Bitwise AND \\
\inst{lw}   & \hex{D} & \texttt{1101} & I-Type & \texttt{lw \$rt, offset(\$rs)}  & $R[rt] \leftarrow \text{Mem}[R[rs]+\text{off}]$ & Add (Address calc) \\
\inst{j}    & \hex{E} & \texttt{1110} & J-Type & \texttt{j target}               & $PC \leftarrow \text{target}$ & Unused (default Add) \\
\inst{or}   & \hex{F} & \texttt{1111} & R-Type & \texttt{or \$rd, \$rs, \$rt}    & $R[rd] \leftarrow R[rs] \lor R[rt]$ & Bitwise OR \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{MIPS Control Signals — Given an Instruction, Derive the Control Bits}

\begin{vivabox}[Core Viva Topic: MIPS Control Bit Derivation]
The viva explicitly asked: \textit{``Given an instruction (e.g., add, subi, beq), determine all control bits of the processor and explain why each bit has its value.''}
\end{vivabox}

\subsubsection{1. Comprehensive Control Signal Table}
The following table shows the \textbf{exact 12-bit microcode control word} and individual control signals extracted directly from the \texttt{CONTROL\_UNIT} ROM in \texttt{MIPS.circ}:

\begin{table}[h!]
\centering
\scriptsize
\setlength{\tabcolsep}{2.2pt}
\begin{tabularx}{\textwidth}{l c c c c c c c c c c c c}
\toprule
\textbf{Instr} & \textbf{Opcode} & \textbf{Word} & \textbf{Branch} & \textbf{BranchNE} & \textbf{Jump} & \textbf{RegWrite} & \textbf{MemRead} & \textbf{MemWrite} & \textbf{ALUSrc} & \textbf{ALUCtrl} & \textbf{DestSel} & \textbf{MemToReg} \\
& & (12-bit Hex) & [11] & [10] & [9] & [8] & [7] & [6] & [5] & [4:2] & [1] & [0] \\
\midrule
\inst{beq}  & \hex{0} & \hex{804} & \textbf{1} & 0 & 0 & 0 & 0 & 0 & 0 & \texttt{001} (SUB) & 0 & 0 \\
\inst{ori}  & \hex{1} & \hex{12C} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & \textbf{1} & \texttt{011} (OR)  & 0 & 0 \\
\inst{subi} & \hex{2} & \hex{124} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & \textbf{1} & \texttt{001} (SUB) & 0 & 0 \\
\inst{sll}  & \hex{3} & \hex{114} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{101} (SLL) & 0 & 0 \\
\inst{add}  & \hex{4} & \hex{102} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{000} (ADD) & \textbf{1} & 0 \\
\inst{srl}  & \hex{5} & \hex{118} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{110} (SRL) & 0 & 0 \\
\inst{and}  & \hex{6} & \hex{10A} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{010} (AND) & \textbf{1} & 0 \\
\inst{sw}   & \hex{7} & \hex{040} & 0 & 0 & 0 & 0 & 0 & \textbf{1} & 0 & \texttt{000} (ADD) & 0 & 0 \\
\inst{nor}  & \hex{8} & \hex{112} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{100} (NOR) & \textbf{1} & 0 \\
\inst{addi} & \hex{9} & \hex{120} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & \textbf{1} & \texttt{000} (ADD) & 0 & 0 \\
\inst{bneq} & \hex{A} & \hex{C04} & \textbf{1} & \textbf{1} & 0 & 0 & 0 & 0 & 0 & \texttt{001} (SUB) & 0 & 0 \\
\inst{sub}  & \hex{B} & \hex{106} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{001} (SUB) & \textbf{1} & 0 \\
\inst{andi} & \hex{C} & \hex{128} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & \textbf{1} & \texttt{010} (AND) & 0 & 0 \\
\inst{lw}   & \hex{D} & \hex{181} & 0 & 0 & 0 & \textbf{1} & \textbf{1} & 0 & 0 & \texttt{000} (ADD) & 0 & \textbf{1} \\
\inst{j}    & \hex{E} & \hex{200} & 0 & 0 & \textbf{1} & 0 & 0 & 0 & 0 & \texttt{000} (ADD) & 0 & 0 \\
\inst{or}   & \hex{F} & \hex{10E} & 0 & 0 & 0 & \textbf{1} & 0 & 0 & 0 & \texttt{011} (OR)  & \textbf{1} & 0 \\
\bottomrule
\end{tabularx}
\end{table}

\subsubsection{2. Why Each Control Signal Has Its Value (Derivation Rules)}
To derive the signals on the fly during a quiz, reason through the datapath requirements:
\begin{itemize}
  \item \textbf{\texttt{Branch} (Bit 11):} Asserted ($1$) \textbf{only for branch instructions} (\inst{beq}, \inst{bneq}). It gates the comparator condition to select $PC \leftarrow \text{BranchTarget}$.
  \item \textbf{\texttt{BranchNE} (Bit 10):} Asserted ($1$) \textbf{only for \inst{bneq}}. In \texttt{BRANCH\_JUMP\_UNIT}, the branch taken condition is $\text{Branch} \land (\text{Zero} \oplus \text{BranchNE})$. For \inst{beq}, $1 \land (Z \oplus 0) = Z$ (branch if Zero=1). For \inst{bneq}, $1 \land (Z \oplus 1) = \overline{Z}$ (branch if Zero=0).
  \item \textbf{\texttt{Jump} (Bit 9):} Asserted ($1$) \textbf{only for \inst{j}}. Forces the PC multiplexer in \texttt{FETCH\_UNIT} to route $\text{JumpTarget}[7:0]$ directly into the Program Counter.
  \item \textbf{\texttt{RegWrite} (Bit 8):} Asserted ($1$) whenever an instruction updates a register in the Register File. True for all R-type, S-type, I-type arithmetic/logic, and \inst{lw}. False ($0$) for \inst{beq}, \inst{bneq}, \inst{sw}, \inst{j}.
  \item \textbf{\texttt{MemRead} (Bit 7):} Asserted ($1$) \textbf{only for \inst{lw}} (and \inst{pop}) to enable data memory read output onto the \texttt{MemoryReadData} bus.
  \item \textbf{\texttt{MemWrite} (Bit 6):} Asserted ($1$) \textbf{only for \inst{sw}} (and \inst{push}) to latch the contents of $R[rt]$ into data memory.
  \item \textbf{\texttt{ALUSrc} (Bit 5):} Controls the ALU second operand multiplexer in \texttt{DATAPATH\_SELECT}.
    \begin{itemize}
      \item $0$: Operand B is read from register $R[rt]$ (R-type, branch, memory).
      \item $1$: Operand B is the sign-extended 4-bit immediate field (I-type: \inst{addi}, \inst{subi}, \inst{andi}, \inst{ori}).
    \end{itemize}
  \item \textbf{\texttt{ALUCtrl[2:0]} (Bits 4:2):} Direct 3-bit select driving the 8:1 multiplexer in \texttt{ALU\_UNIT}:
    \[
    \texttt{000}=\text{ADD}, \quad \texttt{001}=\text{SUB}, \quad \texttt{010}=\text{AND}, \quad \texttt{011}=\text{OR}, \quad \texttt{100}=\text{NOR}, \quad \texttt{101}=\text{SLL}, \quad \texttt{110}=\text{SRL}
    \]
  \item \textbf{\texttt{DestSel} (Bit 1):} Selects which 4-bit instruction field specifies the destination register:
    \begin{itemize}
      \item $1$: Selects bits [3:0] (\reg{rd} for R-type: \inst{add}, \inst{sub}, \inst{and}, \inst{or}, \inst{nor}).
      \item $0$: Selects bits [7:4] (\reg{rt} for I-type \inst{addi}, \inst{lw}, etc., AND \reg{rd} for S-type \inst{sll}, \inst{srl}!).
    \end{itemize}
  \item \textbf{\texttt{MemToReg} (Bit 0):} Controls the register write-data multiplexer:
    \begin{itemize}
      \item $0$: Write \texttt{ALUResult} into the destination register (all arithmetic, logic, shift).
      \item $1$: Write \texttt{MemoryReadData} into the destination register (\textbf{only \inst{lw}}).
    \end{itemize}
\end{itemize}

\subsubsection{3. Single-Signal Differences Between Instruction Pairs}

\begin{table}[h!]
\centering
\small
\setlength{\tabcolsep}{3.5pt}
\begin{tabularx}{\textwidth}{l l p{4.5cm} X}
\toprule
\textbf{Instruction 1} & \textbf{Instruction 2} & \textbf{Signals That Differ} & \textbf{Architectural Reason} \\
\midrule
\inst{add} (\hex{102}) & \inst{sub} (\hex{106}) & Only \texttt{ALUCtrl} changes (\texttt{000} vs. \texttt{001}). & Datapath is identical; only ALU operation differs. \\
\inst{beq} (\hex{804}) & \inst{bneq} (\hex{C04})& Only \texttt{BranchNE} changes ($0$ vs. $1$). & Inverts the branch condition evaluation. \\
\inst{add} (\hex{102}) & \inst{addi} (\hex{120})& \texttt{ALUSrc} ($0 \to 1$) and \texttt{DestSel} ($1 \to 0$). & Second operand comes from immediate; dest is \reg{rt}. \\
\inst{lw} (\hex{181})  & \inst{sw} (\hex{040})  & \texttt{MemRead} ($1 \to 0$), \texttt{MemWrite} ($0 \to 1$), \texttt{RegWrite} ($1 \to 0$), \texttt{MemToReg} ($1 \to 0$). & Load reads memory to reg; Store writes reg to memory. \\
\inst{sll} (\hex{114}) & \inst{srl} (\hex{118}) & Only \texttt{ALUCtrl} changes (\texttt{101} vs. \texttt{110}). & Selects left vs. right barrel shifter. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Datapath Subcircuits \& Hardware Execution Flow}

\begin{enumerate}
  \item \textbf{\texttt{FETCH\_UNIT}:} Holds Program Counter (8-bit register) and Instruction ROM (256$\times$16). Computes $PC + 1$. A 4:1 multiplexer controlled by \texttt{PCSource[1:0]} selects:
    \begin{itemize}
      \item \texttt{00}: Next sequential instruction ($PC + 1$).
      \item \texttt{01}: Taken branch target ($\text{BranchTarget} = PC + 1 + \text{SignExt}(\text{offset})$).
      \item \texttt{10}: Jump target ($\text{JumpTarget} = \text{TargetAddress}[7:0]$).
    \end{itemize}
  \item \textbf{\texttt{INSTRUCTION\_DECODER}:} Unpacks 16-bit word into \texttt{Opcode[15:12]}, \texttt{Register1[11:8]}, \texttt{Register2[7:4]}, \texttt{ImmediateOrLow[3:0]}, and \texttt{JumpAddress[11:4]}.
  \item \textbf{\texttt{REGISTER\_FILE}:} Dual-read, single-write register bank with 6 4-bit registers (\reg{\$zero}, \reg{\$t0}--\reg{\$t4}). \reg{\$zero} hardwired to 0. Writing is synchronous on the falling clock edge when \texttt{RegWrite = 1}.
  \item \textbf{\texttt{ALU\_UNIT}:} 4-bit arithmetic and logic core with 8:1 multiplexer. Includes 4-bit adder, subtractor, AND gate, OR gate, NOR gate, left shifter, and right shifter. A 4-bit comparator asserts \texttt{Zero = 1} when \texttt{ALUResult == 0000}.
  \item \textbf{\texttt{ADDRESS\_UNIT}:} Computes memory effective address: $\text{ZeroExt}(R[base]) + \text{SignExt}(\text{offset})$.
  \item \textbf{\texttt{MEMORY\_UNIT} \& \texttt{STACK\_MEMORY}:} Manages 8-bit addressing to 4-bit data words. Handles hardware stack interception when base register code is \texttt{0110} (\reg{\$sp}).
\end{enumerate}

\subsection{Dedicated Hardware Stack: \texttt{push} and \texttt{pop}}

Rather than requiring software to manually increment and decrement pointers, the custom processor features \textbf{hardware-managed stack operations}:

\begin{formulabox}[Hardware Stack Operation Protocol]
\begin{itemize}
  \item \textbf{Stack Pointer (\$sp):} An internal 8-bit up/down counter initialized to \hex{FF}.
  \item \textbf{Base Register Interception:} When the base register field of a memory instruction is \texttt{0110} (\hex{6}), \texttt{MEMORY\_UNIT} routes the transaction to the stack controller:
  \item \textbf{\texttt{push \$tX}:}
    \begin{itemize}
      \item Assembled as: \inst{sw \$tX, 0(\$sp)} $\implies$ Opcode \hex{7}, Base \hex{6}, Target \hex{X}, Offset \hex{0}.
      \item Hardware writes $R[tX]$ to $\text{Mem}[SP]$ and automatically \textbf{decrements \$sp by 1}.
    \end{itemize}
  \item \textbf{\texttt{pop \$tX}:}
    \begin{itemize}
      \item Assembled as: \inst{lw \$tX, 0(\$sp)} $\implies$ Opcode \hex{D}, Base \hex{6}, Target \hex{X}, Offset \hex{0}.
      \item Hardware automatically \textbf{increments \$sp by 1} and loads $\text{Mem}[SP]$ into $R[tX]$.
    \end{itemize}
  \item \textbf{Quiz Trap:} Normal \inst{lw}/\inst{sw} with non-zero offsets using \reg{\$sp} (e.g., \inst{lw \$t0, 4(\$sp)}) are \textbf{explicitly rejected by the assembler}!
\end{itemize}
\end{formulabox}

\subsection{Assembler Mechanics \& Automatic Far-Branch Expansion}

In our 4-bit MIPS architecture, conditional branch offsets are limited to a \textbf{4-bit signed integer}:
\[
\text{Valid Branch Offset Range} = [-8, \; +7]
\]
Because instruction addresses advance by $+1$ word per instruction:
\[
\text{Offset} = \text{Target\_Address} - (PC + 1)
\]
If the target label is further than $+7$ instructions ahead or $-8$ instructions behind, it \textbf{cannot fit in 4 bits}.

\begin{vivabox}[Far-Branch Expansion Algorithm]
The two-pass assembler automatically detects out-of-range branches and transforms them into an \textbf{inverted branch jumping over an unconditional absolute jump}:
\[
\text{Original:} \quad \texttt{beq \$rs, \$rt, FarTarget}
\]
Expands into 2 instructions:
\[
\begin{aligned}
&\texttt{bneq \$rs, \$rt, +1} \quad \text{// If NOT equal, skip the jump!} \\
&\texttt{j FarTarget} \qquad\qquad \text{// Unconditional jump to 8-bit target!}
\end{aligned}
\]
Notice: If condition is true ($R[rs] == R[rt]$), \inst{bneq} is NOT taken, falling through to execute \inst{j FarTarget}!
\end{vivabox}

\subsection{Walkthrough of Repository Test Program (\texttt{code.asm} / \texttt{code.lst})}

\begin{lstlisting}[language={[x86masm]Assembler}, caption={Comprehensive ISA Test Program (\texttt{code.lst})}]
ADDR  HEX   BINARY               SOURCE
00    9021  1001 0000 0010 0001  addi $t1, $zero, 1    // $t1 = 1
01    9033  1001 0000 0011 0011  addi $t2, $zero, 3    // $t2 = 3
02    4231  0100 0010 0011 0001  add  $t0, $t1, $t2     // $t0 = 1 + 3 = 4
03    4134  0100 0001 0011 0100  add  $t3, $t0, $t2     // $t3 = 4 + 3 = 7
04    4125  0100 0001 0010 0101  add  $t4, $t0, $t1     // $t4 = 4 + 1 = 5
05    7323  0111 0011 0010 0011  sw   $t1, 3($t2)      // mem[$t2+3] = mem[6] = 1
06    3222  0011 0010 0010 0010  sll  $t1, $t1, 2      // $t1 = 1 << 2 = 4
07    0121  0000 0001 0010 0001  beq  $t0, $t1, label1  // 4 == 4 -> Branch taken!
08    E1A0  1110 0001 1010 0000  j    end
// --- label1 (Address 0x09) ---
09    B415  1011 0100 0001 0101  sub  $t4, $t3, $t0     // $t4 = 7 - 4 = 3
0A    2441  0010 0100 0100 0001  subi $t3, $t3, 1      // $t3 = 7 - 1 = 6
0B    5441  0101 0100 0100 0001  srl  $t3, $t3, 1      // $t3 = 6 >> 1 = 3
0C    D323  1101 0011 0010 0011  lw   $t1, 3($t2)      // $t1 = mem[6] = 1
0D    6241  0110 0010 0100 0001  and  $t0, $t1, $t3     // $t0 = 1 & 3 = 1
0E    F452  1111 0100 0101 0010  or   $t1, $t3, $t4     // $t1 = 3 | 3 = 3
0F    E180  1110 0001 1000 0000  j    label2
// --- label3 (Address 0x10) ---
10    7610  0111 0110 0001 0000  push $t0              // mem[FF] = 1, sp -> FE
11    7620  0111 0110 0010 0000  push $t1              // mem[FE] = 3, sp -> FD
12    1114  0001 0001 0001 0100  ori  $t0, $t0, 4      // $t0 = 1 | 4 = 5
13    D610  1101 0110 0001 0000  pop  $t0              // $t0 = mem[FE] = 3, sp -> FE
14    C330  1100 0011 0011 0000  andi $t2, $t2, 0      // $t2 = 0
15    D630  1101 0110 0011 0000  pop  $t2              // $t2 = mem[FF] = 1, sp -> FF
16    8333  1000 0011 0011 0011  nor  $t2, $t2, $t2     // $t2 = ~(1 | 1) = -2 (0xE)
17    E1A0  1110 0001 1010 0000  j    end
// --- label2 (Address 0x18) ---
18    0131  0000 0001 0011 0001  bneq $t0, $t2, label3 [far branch expanded: beq +1]
19    E100  1110 0001 0000 0000  j    label3           [assembler inserted]
// --- end: Terminal Self-Loop (Address 0x1A) ---
1A    000F  0000 0000 0000 1111  beq  $zero, $zero, -1 [assembler self-loop]
\end{lstlisting}

\begin{quiztrapbox}[Branch Calculation in 4-Bit MIPS vs. Standard MIPS]
\begin{itemize}
  \item \textbf{Word Addressing vs. Byte Addressing:} Standard 32-bit MIPS instructions are 4 bytes wide, so branch offsets are multiplied by 4 (shifted left by 2) during execution. In our 4-bit MIPS, memory is \textbf{word-addressed}: instructions advance by $+1$. Therefore, \textbf{no shift by 2 is performed}!
  \item \textbf{Relative to $PC+1$:} The branch offset is calculated relative to $PC+1$, NOT current $PC$:
    \[
    \text{Offset} = \text{Target} - (PC + 1)
    \]
  \item \textbf{Look at line 0x07:} \texttt{beq \$t0, \$t1, label1}. $PC = \hex{07}$, Target = \hex{09}.
    \[
    \text{Offset} = \hex{09} - (\hex{07} + 1) = \hex{09} - \hex{08} = +1 = \bin{0001}
    \]
    Machine code: Opcode \texttt{0000}, rs \texttt{0001}, rt \texttt{0010}, imm \texttt{0001} $\implies$ \hex{0121}!
\end{itemize}
\end{quiztrapbox}
"""
