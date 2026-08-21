import gradio as gr
import os
from model_handler import VideoGenerator
from storage_manager import save_video, get_all_videos

generator = VideoGenerator()

def process_generation(prompt, main_image, *char_inputs):
    # Extract character data from flat list
    # char_inputs contains [img1, txt1, img2, txt2 ...]
    characters = []
    for i in range(0, len(char_inputs), 2):
        img = char_inputs[i]
        txt = char_inputs[i+1]
        if img is not None and txt:
            characters.append({"image": img, "description": txt})

    temp_video = generator.generate(prompt, main_image, characters)
    permanent_video = save_video(temp_video)
    return permanent_video, get_all_videos()

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Sora 2 - MiniMax-H3 Video Generator")
    
    with gr.Row():
        with gr.Column(scale=2):
            prompt = gr.Textbox(label="Prompt", placeholder="Describe the scene you want to generate...", lines=3)
            main_image = gr.Image(label="Base Image Reference (Optional)", type="filepath")
            
            with gr.Accordion("Character Reference Library (Optional - Up to 10)", open=False):
                char_inputs = []
                for i in range(10):
                    with gr.Row():
                        c_img = gr.Image(label=f"Char {i+1} Image", type="filepath")
                        c_txt = gr.Textbox(label=f"Char {i+1} Name/Description")
                        char_inputs.extend([c_img, c_txt])
            
            generate_btn = gr.Button("Generate Video (19:6, 15s)", variant="primary")

        with gr.Column(scale=1):
            gr.Markdown("### Video Library")
            library_gallery = gr.Gallery(value=get_all_videos(), label="Generated History", columns=1)
    
    with gr.Row():
        output_video = gr.Video(label="Latest Generation")

    generate_btn.click(
        fn=process_generation,
        inputs=[prompt, main_image] + char_inputs,
        outputs=[output_video, library_gallery]
    )

if __name__ == "__main__":
    demo.launch()