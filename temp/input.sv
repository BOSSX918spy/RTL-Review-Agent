module rr_arbiter (
    input  logic  clk,
    input  logic  rst,
    input  logic [3:0] req,
    output logic [3:0] grant
);

    logic [1:0] ptr;

  always_ff @(posedge clk or negedge rst) begin
    if (!rst)
            ptr <= 2'd0;
        else begin
            if (grant[0]) ptr <= 2'd1;
            else if (grant[1]) ptr <= 2'd2;
            else if (grant[2]) ptr <= 2'd3;
            else if (grant[3]) ptr <= 2'd0;
        end
    end

    always_comb begin
        grant = 4'b0000;

        case (ptr)

            2'd0: begin
                if (req[0]) grant[0] = 1'b1;
                else if (req[1]) grant[1] = 1'b1;
                else if (req[2]) grant[2] = 1'b1;
                else if (req[3]) grant[3] = 1'b1;
            end

            2'd1: begin
                if (req[1]) grant[1] = 1'b1;
                else if (req[2]) grant[2] = 1'b1;
                else if (req[3]) grant[3] = 1'b1;
                else if (req[0]) grant[0] = 1'b1;
            end

            2'd2: begin
                if (req[2]) grant[2] = 1'b1;
                else if (req[3]) grant[3] = 1'b1;
                else if (req[0]) grant[0] = 1'b1;
                else if (req[1]) grant[1] = 1'b1;
            end

            2'd3: begin
                if (req[3]) grant[3] = 1'b1;
                else if (req[0]) grant[0] = 1'b1;
                else if (req[1]) grant[1] = 1'b1;
                else if (req[2]) grant[2] = 1'b1;
            end

            default: grant = 4'b0000;

        endcase
    end

endmodule