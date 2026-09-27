#include <stdlib.h>
#include <stdio.h>
#include <raylib.h>

int main() {
	// Window initialization
	const int screenWidth = 800;
	const int screenHeight = 600;

	InitWindow(screenWidth, screenHeight, "Galaga Star Wars");
	SetTargetFPS(60);

	// Game loop
	while (!WindowShouldClose()) {
		// Update


		// Draw
		BeginDrawing();

		ClearBackground(BLACK);
		DrawText("To my Dad.\nWho introduced me to Star Wars\nand taught me about Computers.", 10, 200, 20, RAYWHITE);
		EndDrawing();
	}

	CloseWindow();
	return 0; 
}
