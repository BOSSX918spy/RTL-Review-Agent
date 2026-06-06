module test(
    input logic clk,
    output logic out
);

always_comb begin
    if(clk)
        out = 1'b1;
end

endmodule