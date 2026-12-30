// SWYNEX Task 01 - Specify logic
// Assumption: active-high synchronous reset, sampled on posedge clk.
// Reset has priority and clears output_y. Otherwise output_y captures
// enable & input_a & input_b on each rising clock edge.
module digital_controller (
    input  wire clk,
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output reg  output_y
);
    always @(posedge clk) begin
        if (reset)
            output_y <= 1'b0;
        else
            output_y <= enable & input_a & input_b;
    end
endmodule
