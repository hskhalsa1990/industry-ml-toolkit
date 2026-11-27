# Polyglot kernel — one small 3D computation in 109 languages

Every `poly_<language>_<file>` file contains the **same program**: a 21 × 21 grid, `x = (i-10)·0.3`, `y = (j-10)·0.3`,
`z = sin(√(x²+y²))`, printed as 441 rows of `x,y,z` (`%.1f,%.1f,%.4f`). The result is the ripple surface
drawn in `fig_3d_polyglot.png`.

## Honest status
* **13 of 109 were executed in the build sandbox** (Python, C, C++, Java, JavaScript, TypeScript, Perl, awk, Bash+bc, SQL (SQLite), LaTeX (pgfmath), x86-64 assembly, and a sed formatter) and their output matches the NumPy reference within 2·10⁻⁴.
* **The other languages were written carefully but never compiled or run here** (no compiler/interpreter installed, no network). Treat them as reference implementations that may need small fixes (imports, formatting helpers, version differences).
* 5 entries are not programs in the usual sense (LabVIEW, Scratch, Ladder Logic, Batchfile, sed) — see the notes column.

## Run the verified ones
```bash
python polyglot_run_all.py          # runs everything installed, writes polyout_*.csv + polyout_status.json
python make_3d_extra.py             # redraws the 3D sheets (uses polyout_*.csv when present)
```
`run_all.py` skips any language whose toolchain is missing and says so.

## Languages
| Language | File | Status | Notes |
|---|---|---|---|
| ABAP | `poly_abap_kernel.abap` | 📝 written, not run here |  |
| ActionScript | `poly_actionscript_Kernel.as` | 📝 written, not run here |  |
| Ada | `poly_ada_kernel.adb` | 📝 written, not run here |  |
| ALGOL (Algol 68) | `poly_algol_kernel.a68` | 📝 written, not run here |  |
| Apex | `poly_apex_Kernel.cls` | 📝 written, not run here |  |
| APL (Dyalog) | `poly_apl_kernel.apl` | 📝 written, not run here |  |
| AppleScript | `poly_applescript_kernel.applescript` | 📝 written, not run here | Shells out to awk for the maths |
| Assembly (x86-64, GNU as + libm) | `poly_assembly_kernel.s` | ✅ verified here | x86-64 Linux, GNU as + libm (verified) |
| AutoHotkey v2 | `poly_autohotkey_kernel.ahk` | 📝 written, not run here |  |
| AWK | `poly_awk_kernel.awk` | ✅ verified here |  |
| B (fixed-point, integers only) | `poly_b_kernel.b` | 📝 written, not run here | Original B has no floats: prints x*10, y*10, z*10000 as integers |
| Bash (+ bc) | `poly_bash_kernel.sh` | ✅ verified here | Loops in Bash, sine from bc -l |
| BASIC (QBasic / FreeBASIC) | `poly_basic_kernel.bas` | 📝 written, not run here |  |
| Batchfile (driver only) | `poly_batchfile_kernel.bat` | 🧩 notes/driver | cmd.exe has no float maths - driver that runs/compares other kernels |
| C | `poly_c_kernel.c` | ✅ verified here |  |
| C# | `poly_csharp_Kernel.cs` | 📝 written, not run here |  |
| C++ | `poly_cpp_kernel.cpp` | ✅ verified here |  |
| Chapel | `poly_chapel_kernel.chpl` | 📝 written, not run here |  |
| Clojure | `poly_clojure_kernel.clj` | 📝 written, not run here |  |
| COBOL (GnuCOBOL) | `poly_cobol_kernel.cob` | 📝 written, not run here |  |
| CoffeeScript | `poly_coffeescript_kernel.coffee` | 📝 written, not run here |  |
| ColdFusion (CFML) | `poly_coldfusion_kernel.cfm` | 📝 written, not run here |  |
| Common Lisp | `poly_commonlisp_kernel.lisp` | 📝 written, not run here |  |
| Crystal | `poly_crystal_kernel.cr` | 📝 written, not run here |  |
| CSS (calc(), sin(), hypot()) | `poly_css_kernel.html` | 📝 written, not run here | Heights computed by CSS sin()/hypot() (modern browsers); JS only creates cells |
| CUDA | `poly_cuda_kernel.cu` | 📝 written, not run here | Needs an NVIDIA GPU + nvcc |
| D | `poly_d_kernel.d` | 📝 written, not run here |  |
| Dart | `poly_dart_kernel.dart` | 📝 written, not run here |  |
| Delphi / Object Pascal | `poly_delphi_Kernel.dpr` | 📝 written, not run here |  |
| Elixir | `poly_elixir_kernel.exs` | 📝 written, not run here |  |
| Elm | `poly_elm_Kernel.elm` | 📝 written, not run here |  |
| Emacs Lisp | `poly_emacslisp_kernel.el` | 📝 written, not run here |  |
| Erlang | `poly_erlang_kernel.erl` | 📝 written, not run here |  |
| F# | `poly_fsharp_kernel.fsx` | 📝 written, not run here |  |
| Factor | `poly_factor_kernel.factor` | 📝 written, not run here |  |
| Forth (gforth) | `poly_forth_kernel.fs` | 📝 written, not run here |  |
| Fortran | `poly_fortran_kernel.f90` | 📝 written, not run here |  |
| GDScript (Godot 4) | `poly_gdscript_kernel.gd` | 📝 written, not run here |  |
| Go (Golang) | `poly_go_kernel.go` | 📝 written, not run here |  |
| Groovy | `poly_groovy_kernel.groovy` | 📝 written, not run here |  |
| Hack (HHVM) | `poly_hack_kernel.hack` | 📝 written, not run here |  |
| Haskell | `poly_haskell_kernel.hs` | 📝 written, not run here |  |
| Haxe | `poly_haxe_Kernel.hx` | 📝 written, not run here |  |
| HTML (+ canvas) | `poly_html_kernel.html` | 📝 written, not run here | Maths in inline JavaScript, drawn on <canvas> |
| Idris 2 | `poly_idris_Kernel.idr` | 📝 written, not run here |  |
| Io | `poly_io_kernel.io` | 📝 written, not run here |  |
| J | `poly_j_kernel.ijs` | 📝 written, not run here |  |
| Java | `poly_java_Kernel.java` | ✅ verified here |  |
| JavaScript (Node.js) | `poly_javascript_kernel.js` | ✅ verified here |  |
| Julia | `poly_julia_kernel.jl` | 📝 written, not run here |  |
| Kotlin | `poly_kotlin_kernel.kt` | 📝 written, not run here |  |
| LabVIEW (graphical G language) | `poly_labview_kernel.md` | 🧩 notes/driver | Graphical language - block-diagram instructions in kernel.md |
| Ladder Logic (IEC 61131-3, Structured Text view) | `poly_ladderlogic_kernel.st` | 🧩 notes/driver | Rungs cannot loop over a grid - IEC 61131-3 Structured Text equivalent |
| Lean 4 | `poly_lean_Kernel.lean` | 📝 written, not run here |  |
| Lisp (Scheme-flavoured / generic) | `poly_lisp_kernel.lsp` | 📝 written, not run here |  |
| Logo (UCBLogo) | `poly_logo_kernel.lg` | 📝 written, not run here |  |
| Lua | `poly_lua_kernel.lua` | 📝 written, not run here |  |
| MATLAB | `poly_matlab_kernel.m` | 📝 written, not run here | Also draws surf() |
| Mercury | `poly_mercury_kernel.m.mercury` | 📝 written, not run here |  |
| Modula-2 | `poly_modula2_Kernel.mod` | 📝 written, not run here |  |
| Mojo | `poly_mojo_kernel.mojo` | 📝 written, not run here |  |
| Nim | `poly_nim_kernel.nim` | 📝 written, not run here |  |
| Nix | `poly_nix_kernel.nix` | 📝 written, not run here | No math library: Taylor-series sine |
| Objective-C | `poly_objectivec_kernel.m` | 📝 written, not run here |  |
| OCaml | `poly_ocaml_kernel.ml` | 📝 written, not run here |  |
| Octave | `poly_octave_kernel.m.octave` | 📝 written, not run here |  |
| Odin | `poly_odin_kernel.odin` | 📝 written, not run here |  |
| OpenCL | `poly_opencl_kernel.cl` | 📝 written, not run here | Device code only - needs a host program |
| Pascal (Free Pascal) | `poly_pascal_kernel.pas` | 📝 written, not run here |  |
| Perl | `poly_perl_kernel.pl` | ✅ verified here |  |
| PHP | `poly_php_kernel.php` | 📝 written, not run here |  |
| PL/SQL (Oracle) | `poly_plsql_kernel.sql.plsql` | 📝 written, not run here |  |
| PostScript | `poly_postscript_kernel.ps` | 📝 written, not run here |  |
| PowerShell | `poly_powershell_kernel.ps1` | 📝 written, not run here |  |
| Processing (Java mode, 3D renderer) | `poly_processing_kernel.pde` | 📝 written, not run here | Also draws a rotating P3D surface |
| Prolog (SWI-Prolog) | `poly_prolog_kernel.pl.prolog` | 📝 written, not run here |  |
| PureScript | `poly_purescript_Kernel.purs` | 📝 written, not run here |  |
| Python | `poly_python_kernel.py` | ✅ verified here |  |
| Q# (Microsoft Quantum, classical part) | `poly_qsharp_Kernel.qs` | 📝 written, not run here |  |
| R | `poly_r_kernel.R` | 📝 written, not run here | Also draws persp() |
| Racket | `poly_racket_kernel.rkt` | 📝 written, not run here |  |
| Raku | `poly_raku_kernel.raku` | 📝 written, not run here |  |
| Reason (ReasonML / OCaml syntax) | `poly_reason_kernel.re` | 📝 written, not run here |  |
| REXX (Regina) | `poly_rexx_kernel.rexx` | 📝 written, not run here |  |
| Ruby | `poly_ruby_kernel.rb` | 📝 written, not run here |  |
| Rust | `poly_rust_kernel.rs` | 📝 written, not run here |  |
| SAS | `poly_sas_kernel.sas` | 📝 written, not run here |  |
| Scala 3 | `poly_scala_Kernel.scala` | 📝 written, not run here |  |
| Scheme (R7RS) | `poly_scheme_kernel.scm` | 📝 written, not run here |  |
| Scratch (block language) | `poly_scratch_kernel.md` | 🧩 notes/driver | Graphical language - block script in kernel.md |
| Sed (formatter, not a calculator) | `poly_sed_kernel.sed` | ✅ verified here (formatter) | sed cannot do arithmetic - formatter that turns any kernel CSV into gnuplot blocks |
| Smalltalk (Pharo / GNU Smalltalk) | `poly_smalltalk_kernel.st.smalltalk` | 📝 written, not run here |  |
| Solidity (fixed-point, 1e6) | `poly_solidity_Kernel.sol` | 📝 written, not run here | EVM has no floats: int256 x 1e6 fixed-point, Taylor-series sine |
| SQL (SQLite recursive CTE) | `poly_sql_kernel.sql` | ✅ verified here | SQLite recursive CTE (verified via Python's sqlite3) |
| Standard ML | `poly_standardml_kernel.sml` | 📝 written, not run here |  |
| Swift | `poly_swift_kernel.swift` | 📝 written, not run here |  |
| Tcl | `poly_tcl_kernel.tcl` | 📝 written, not run here |  |
| TeX / LaTeX (typesetting, pgfmath) | `poly_latex_kernel.tex` | ✅ verified here | pgfmath writes kernel_out.csv (verified with pdflatex) |
| TypeScript | `poly_typescript_kernel.ts` | ✅ verified here | Compiled with tsc, run with node |
| Vala | `poly_vala_kernel.vala` | 📝 written, not run here |  |
| VBA (Excel / Word macro) | `poly_vba_kernel.bas.vba` | 📝 written, not run here |  |
| VBScript | `poly_vbscript_kernel.vbs` | 📝 written, not run here |  |
| Verilog (HDL, simulation) | `poly_verilog_kernel.v` | 📝 written, not run here | Behavioural testbench (simulation), not synthesizable |
| VHDL (HDL, simulation) | `poly_vhdl_kernel.vhd` | 📝 written, not run here | Behavioural testbench (simulation); number formatting is rough |
| Visual Basic .NET | `poly_vbnet_Kernel.vb` | 📝 written, not run here |  |
| Vyper (fixed-point, 1e6) | `poly_vyper_kernel.vy` | 📝 written, not run here | EVM has no floats: int256 x 1e6 fixed-point, Taylor-series sine |
| WebAssembly (WAT) | `poly_webassembly_kernel.wat` | 📝 written, not run here | Imports Math.sin/sqrt from the JS host |
| Wolfram Language | `poly_wolfram_kernel.wl` | 📝 written, not run here | Also draws Plot3D |
| Zig | `poly_zig_kernel.zig` | 📝 written, not run here |  |
