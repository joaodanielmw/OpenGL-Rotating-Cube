#version 330 core

out vec4 FragColor;
in vec3 f_Coord;

void main(void){
    float shade = f_Coord.z * 0.5 + 0.5;
    FragColor = vec4(vec3(1.0 - shade), 1.0);
}