SEC6_MIPS_ONLINE = r"""
\section{MIPS Online Exam \& Recursive Assembly Programming}

\subsection{Standard 32-Bit MIPS vs. Custom 4-Bit MIPS: The Critical Distinctions}

While Assignment 3 implements a simplified 4-bit educational processor, the \textbf{MIPS Online Exam} evaluates programming proficiency in the standard \textbf{32-bit MIPS ISA} (simulated via MARS or SPIM). 

\begin{table}[h!]
\centering
\small
\begin{tabularx}{\textwidth}{l p{5.5cm} p{5.5cm}}
\toprule
\textbf{Feature} & \textbf{Standard 32-Bit MIPS (Online Exam)} & \textbf{Custom 4-Bit MIPS (Assignment 3)} \\
\midrule
\textbf{Word Size} & 32 bits (4 bytes) & 4 bits (1 nibble) \\
\textbf{Addressing} & \textbf{Byte-addressed} (words at multiples of 4: 0, 4, 8, 12\dots) & \textbf{Word-addressed} (addresses advance by $+1$: 0, 1, 2\dots) \\
\textbf{Registers} & 32 GPRs (\reg{\$zero}, \reg{\$v0-\$v1}, \reg{\$a0-\$a3}, \reg{\$t0-\$t9}, \reg{\$s0-\$s7}, \reg{\$sp}, \reg{\$ra}\dots) & 6 GPRs (\reg{\$zero}, \reg{\$t0-\$t4}) + HW \reg{\$sp} \\
\textbf{Branch Offsets} & Word-aligned: offset is \textbf{shifted left by 2} ($\times 4$) & Word-addressed: offset is \textbf{NOT shifted} \\
\textbf{Jump Target} & Pseudo-direct: 26 bits shifted left by 2, concatenated with upper 4 bits of PC & 8-bit absolute target \\
\textbf{Stack Behavior} & \textbf{Software managed:} explicit \inst{addi \$sp, \$sp, -X}, \inst{sw}, \inst{lw}, \inst{addi \$sp, \$sp, X} & \textbf{Hardware auto-stack:} \inst{push} and \inst{pop} auto-increment/decrement \\
\textbf{Procedure Calls} & \inst{jal Label} stores return address in \reg{\$ra}; \inst{jr \$ra} returns & Not supported in 4-bit HW (no \reg{\$ra} register) \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Stack Frame Mechanics \& Procedure Calling Conventions}

In 32-bit MIPS, subroutines and recursive procedures follow strict conventions:

\begin{center}
\begin{tikzpicture}[scale=0.85, every node/.style={transform shape}]
  \draw[thick, fill=gray!15] (0, 0) rectangle (6, 0.8) node[pos=0.5] {\footnotesize Higher Memory Addresses};
  \draw[thick, fill=blue!10] (0, 0.8) rectangle (6, 1.6) node[pos=0.5] {\footnotesize Saved \$ra (Return Address)};
  \draw[thick, fill=green!10] (0, 1.6) rectangle (6, 2.4) node[pos=0.5] {\footnotesize Saved Argument Registers (\$a0, \$a1, \$a2, \$a3)};
  \draw[thick, fill=orange!10] (0, 2.4) rectangle (6, 3.2) node[pos=0.5] {\footnotesize Saved Local Variables / Intermediate Results};
  \draw[thick, fill=red!10] (0, 3.2) rectangle (6, 4.0) node[pos=0.5] {\footnotesize New \$sp (Stack Pointer after \texttt{addi \$sp, \$sp, -X})};
  \draw[thick, fill=gray!15] (0, 4.0) rectangle (6, 4.8) node[pos=0.5] {\footnotesize Lower Memory Addresses (Stack grows downward)};

  \draw[-{Stealth}, thick, red] (6.5, 1.0) -- (6.5, 3.8) node[pos=0.5, right, font=\scriptsize] {Stack Growth};
\end{tikzpicture}
\end{center}

\begin{formulabox}[Golden Rules of Recursive MIPS Procedures]
\begin{enumerate}
  \item \textbf{Save \reg{\$ra} Immediately:} Any procedure that contains a \inst{jal} instruction (i.e., calls another procedure or calls itself recursively) \textbf{will overwrite \reg{\$ra}}. You must save \reg{\$ra} onto the stack in the prologue and restore it in the epilogue!
  \item \textbf{Save Arguments That Are Reused:} When calling a child function, \reg{\$a0-\$a3} are used to pass new arguments. If the caller needs the original arguments after the child returns, they \textbf{must be saved to the stack} before the call and reloaded afterwards.
  \item \textbf{Save Intermediate Results Across Calls:} Values in temporary registers (\reg{\$t0-\$t9}) are \textbf{caller-saved} and can be freely clobbered by any child procedure. Save any intermediate sums or left-branch results to the stack before invoking the right branch!
  \item \textbf{Stack Alignment:} Always allocate stack space in multiples of 4 or 8 bytes (e.g., \inst{addi \$sp, \$sp, -24} or \inst{addi \$sp, \$sp, -32}).
  \item \textbf{Symmetric Cleanup:} Every stack allocation \inst{addi \$sp, \$sp, -N} must be matched by an exact deallocation \inst{addi \$sp, \$sp, N} before \inst{jr \$ra}.
\end{enumerate}
\end{formulabox}

\subsection{Array Addressing Idiom in MIPS}

To access array element $A[i]$ where $A$ is an array of 32-bit (4-byte) integers:
\[
\text{Byte Address of } A[i] = \text{Base\_Address}(A) + (i \times 4)
\]
In MIPS assembly, multiplying by 4 is performed with a 2-bit logical left shift (\inst{sll}):
\begin{lstlisting}[language={[x86masm]Assembler}]
# Given: $a0 = base address of array A, $t1 = index i
sll  $t2, $t1, 2          # $t2 = i * 4 (byte offset)
add  $t2, $a0, $t2        # $t2 = base + offset = &A[i]
lw   $t3, 0($t2)          # $t3 = A[i] (load element)
# To store: sw $t3, 0($t2)
\end{lstlisting}

\subsection{Solutions \& Analysis for MIPS Online Exam Problems}

\subsubsection{Section B: \texttt{splitScore} (Divide-and-Conquer Recursion)}

The problem sheet specifies:
\begin{lstlisting}[language=C]
int splitScore(int *A, int low, int high, int bias) {
    if (high < low) return 0;
    if (high == low) {
        if (A[low] == bias) return A[low];
        else return -A[low];
    }
    int mid = (low + high) / 2;
    int left = splitScore(A, low, mid, bias);
    int right = splitScore(A, mid + 1, high, bias);
    return left + right + A[mid];
}
\end{lstlisting}

\begin{lstlisting}[language={[x86masm]Assembler}, caption={Full MIPS Solution for Section B: \texttt{splitScore}}]
# Arguments: $a0 = A, $a1 = low, $a2 = high, $a3 = bias
# Return value: $v0
splitScore:
    # 1. Allocate stack frame (24 bytes)
    addi $sp, $sp, -24
    sw   $ra, 20($sp)
    sw   $a0, 16($sp)
    sw   $a1, 12($sp)
    sw   $a2, 8($sp)
    sw   $a3, 4($sp)

    # 2. Base Case 1: if (high < low) return 0
    slt  $t0, $a2, $a1
    bne  $t0, $zero, ret_zero

    # 3. Base Case 2: if (high == low)
    bne  $a1, $a2, recursive_split
    sll  $t1, $a1, 2          # low * 4
    add  $t1, $a0, $t1        # &A[low]
    lw   $t2, 0($t1)          # $t2 = A[low]
    beq  $t2, $a3, is_bias
    sub  $v0, $zero, $t2      # return -A[low]
    j    epilogue
is_bias:
    move $v0, $t2             # return A[low]
    j    epilogue

ret_zero:
    li   $v0, 0
    j    epilogue

recursive_split:
    # int mid = (low + high) / 2
    add  $t3, $a1, $a2
    sra  $t3, $t3, 1          # mid in $t3

    # Save mid across calls into stack offset 0
    sw   $t3, 0($sp)

    # left = splitScore(A, low, mid, bias)
    # $a0 and $a3 unchanged; $a1 is low; $a2 becomes mid
    move $a2, $t3
    jal  splitScore

    # Save left result to stack
    sw   $v0, 12($sp)         # Reuse low slot for left result!

    # right = splitScore(A, mid + 1, high, bias)
    lw   $a0, 16($sp)         # Reload original A
    lw   $t3, 0($sp)          # Reload mid
    addi $a1, $t3, 1          # low = mid + 1
    lw   $a2, 8($sp)          # Reload original high
    lw   $a3, 4($sp)          # Reload bias
    jal  splitScore           # $v0 now holds right

    # Compute: left + right + A[mid]
    lw   $t4, 12($sp)         # $t4 = left
    add  $v0, $t4, $v0        # $v0 = left + right

    lw   $a0, 16($sp)         # Reload A
    lw   $t3, 0($sp)          # Reload mid
    sll  $t5, $t3, 2
    add  $t5, $a0, $t5
    lw   $t6, 0($t5)          # $t6 = A[mid]
    add  $v0, $v0, $t6        # return left + right + A[mid]

epilogue:
    lw   $ra, 20($sp)
    addi $sp, $sp, 24
    jr   $ra
\end{lstlisting}

\subsubsection{Section C: \texttt{arrayScore} (Loop + Double Recursion)}

\begin{lstlisting}[language=C]
int arrayScore(int A[], int low, int high) {
    if (low > high) return 0;
    int sum = 0;
    for(int i = low; i != high; i++) {
        sum += A[i] * (i - low + 1);
    }
    int left = arrayScore(A, low - 1, high);
    int right = arrayScore(A, low, high + 1);
    return left - right + sum + A[low] + A[high];
}
\end{lstlisting}

\begin{formulabox}[Key Translation Points for Section C]
\begin{itemize}
  \item \textbf{Loop Translation:} Accumulate $A[i] \times (i - \text{low} + 1)$ in a temporary register (e.g. \reg{\$t0}), then save \texttt{sum} to stack before recursing.
  \item \textbf{Multiplication:} Use \inst{mul \$dest, \$src1, \$src2} for 32-bit integer product.
  \item \textbf{Notice the Typo in the Original Paper:} The original question had recursive calls moving away from the base condition ($low-1$ and $high+1$). In the exam, faithfully translate the written logic as provided.
\end{itemize}
\end{formulabox}

\subsubsection{Section A: \texttt{arrayScore} with Conditional Loop Accumulation}

\begin{lstlisting}[language=C]
int arrayScore(int A[], int low, int high, int factor) {
    if (low > high) return 0;
    int sum = 0;
    for(int i = low; i != high; i++) {
        if(A[i] > high) sum += A[i] * (i - low + 1);
        else if(A[i] != low) sum += A[i] * i;
        else sum -= A[i] * factor;
    }
    int mid = (low + high) / 2;
    int left = arrayScore(A, mid, high + 1, factor - 1);
    return left + sum + A[mid];
}
\end{lstlisting}

\begin{formulabox}[Key Translation Points for Section A]
\begin{itemize}
  \item \textbf{Branching in Loop:}
    \begin{itemize}
      \item \texttt{if (A[i] > high)}: \inst{slt \$t4, \$a2, \$t3} followed by \inst{bne \$t4, \$zero, if\_body}.
      \item \texttt{else if (A[i] != low)}: \inst{bne \$t3, \$a1, else\_if\_body}.
      \item \texttt{else}: subtract $A[i] \times \text{factor}$.
    \end{itemize}
  \item \textbf{Parameter Passing for Recursive Call:}
    \begin{itemize}
      \item New \texttt{low}: \texttt{mid} $\implies$ \inst{move \$a1, \$t1}.
      \item New \texttt{high}: \texttt{high + 1} $\implies$ \inst{addi \$a2, \$a2, 1}.
      \item New \texttt{factor}: \texttt{factor - 1} $\implies$ \inst{addi \$a3, \$a3, -1}.
    \end{itemize}
\end{itemize}
\end{formulabox}
"""
