#!/usr/bin/env python3
import sys
import subprocess
from pathlib import Path

# Import sections
from notes_generator.preamble import PREAMBLE
from notes_generator.sec0_intro import SEC0_INTRO
from notes_generator.sec1_big_picture import SEC1_BIG_PICTURE
from notes_generator.sec2_arithmetic import SEC2_ARITHMETIC
from notes_generator.sec3_alu import SEC3_ALU
from notes_generator.sec4_fpa import SEC4_FPA
from notes_generator.sec5_mips import SEC5_MIPS
from notes_generator.sec6_mips_online import SEC6_MIPS_ONLINE
from notes_generator.sec7_reference_tables import SEC7_REFERENCE_TABLES
from notes_generator.sec8_formulas import SEC8_FORMULAS
from notes_generator.sec9_traps import SEC9_TRAPS
from notes_generator.sec10_question_bank import SEC10_QUESTION_BANK
from notes_generator.sec11_revision_plans import SEC11_REVISION_PLANS
from notes_generator.appendix import APPENDIX

def main():
    tex_path = Path("CSE210_Master_Notes.tex")
    pdf_path = Path("CSE210_Master_Notes.pdf")

    full_tex = "\n\n".join([
        PREAMBLE,
        r"\begin{document}",
        SEC0_INTRO,
        SEC1_BIG_PICTURE,
        SEC2_ARITHMETIC,
        SEC3_ALU,
        SEC4_FPA,
        SEC5_MIPS,
        SEC6_MIPS_ONLINE,
        SEC7_REFERENCE_TABLES,
        SEC8_FORMULAS,
        SEC9_TRAPS,
        SEC10_QUESTION_BANK,
        SEC11_REVISION_PLANS,
        APPENDIX
    ])

    print(f"Writing {len(full_tex)} characters to {tex_path}...")
    tex_path.write_text(full_tex, encoding="utf-8")

    print("Compiling with tectonic...")
    res = subprocess.run(["tectonic", str(tex_path)], capture_output=True, text=True)

    print("Compilation Exit Code:", res.returncode)
    if res.stdout:
        print("STDOUT:\n", res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)

    if res.returncode == 0 and pdf_path.exists():
        size_kb = pdf_path.stat().st_size / 1024
        print(f"SUCCESS! {pdf_path} created successfully ({size_kb:.1f} KB).")
    else:
        print("FAILED to compile PDF.")
        sys.exit(1)

if __name__ == "__main__":
    main()
