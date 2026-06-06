from ai_agent import explain_lint

rtl = """
always_comb begin
    if(req)
        grant = 1'b1;
end
"""

lint = """
%Warning-LATCH: Signal grant is not assigned in all paths
"""

print(explain_lint(rtl, lint))