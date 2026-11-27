# build: gcc kernel.s -o kernel -lm -no-pie
        .text
        .globl main
main:
        pushq   %rbp
        movq    %rsp, %rbp
        pushq   %rbx
        pushq   %r12
        subq    $48, %rsp
        xorl    %ebx, %ebx              # i
.Li:    xorl    %r12d, %r12d            # j
.Lj:    leal    -10(%rbx), %eax
        cvtsi2sd %eax, %xmm0
        mulsd   .C03(%rip), %xmm0
        movsd   %xmm0, 0(%rsp)          # x
        leal    -10(%r12), %eax
        cvtsi2sd %eax, %xmm0
        mulsd   .C03(%rip), %xmm0
        movsd   %xmm0, 8(%rsp)          # y
        movsd   0(%rsp), %xmm0
        mulsd   %xmm0, %xmm0
        movsd   8(%rsp), %xmm1
        mulsd   %xmm1, %xmm1
        addsd   %xmm1, %xmm0
        call    sqrt@PLT
        call    sin@PLT
        movapd  %xmm0, %xmm2            # z
        movsd   0(%rsp), %xmm0
        movsd   8(%rsp), %xmm1
        leaq    .Lfmt(%rip), %rdi
        movl    $3, %eax
        call    printf@PLT
        incl    %r12d
        cmpl    $21, %r12d
        jl      .Lj
        incl    %ebx
        cmpl    $21, %ebx
        jl      .Li
        addq    $48, %rsp
        popq    %r12
        popq    %rbx
        xorl    %eax, %eax
        popq    %rbp
        ret
        .section .rodata
.Lfmt:  .string "%.1f,%.1f,%.4f\n"
        .align 8
.C03:   .double 0.3
        .section .note.GNU-stack,"",@progbits
