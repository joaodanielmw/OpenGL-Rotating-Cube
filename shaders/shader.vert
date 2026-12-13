#version 330 core

layout(location = 0) in vec3 a_VertCoord;
uniform float u_Time;

out vec3 f_Coord;

void main(void){
    mat3 rx = mat3(
        1.0,  0.0,          0.0,         
        0.0,  cos(u_Time),  sin(u_Time),
        0.0, -sin(u_Time),  cos(u_Time)
    );

    mat3 ry = mat3(
        cos(u_Time),  0.0, sin(u_Time),
        0.0,          1.0, 0.0,
        -sin(u_Time), 0.0, cos(u_Time)
    );

    // mat3 rz = mat3(
    //     cos(u_Time),  sin(u_Time), 0.0,
    //     -sin(u_Time), cos(u_Time), 0.0,
    //     0.0,          0.0,         1.0
    // );

    vec3 rotated = rx * ry * a_VertCoord;
    f_Coord = rotated;

    gl_Position = vec4(rotated.xy, rotated.z * 0.5, 1.0);
}