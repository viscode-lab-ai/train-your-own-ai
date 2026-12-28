# Train Your Own AI Model: Fine-Tuning for Beginners

The code for the free YouTube course by **Viscode Lab AI**. We teach a small AI to understand Hinglish shop
orders, and to write them in one fixed form:

> `2 kilo aloo aur 1 packet doodh bhej do` becomes `potato, 2, kg` and `milk, 1, packet`

Every episode moves the same project forward, and has its own folder.

| Episode | What you learn | Code |
|---|---|---|
| 1 | Example, answer, mistake, small correction, repeat. A tiny program learns the price of potatoes | [episode-01-what-training-means](episode-01-what-training-means) |
| 2 | Load a small model, choose one answer form, write an exam, and count three scores | [episode-02-first-exam](episode-02-first-exam) |
| 3 | Good examples matter more than many. Write, make, count, clean, split and read them | [episode-03-prepare-training-data](episode-03-prepare-training-data) |
| 4 | LoRA, round, step size and batch. Train on your own computer or in Colab | [episode-04-first-training](episode-04-first-training) |
| 5 | The same exam after training, every wrong answer, groups of mistakes, and overfitting | [episode-05-report-card](episode-05-report-card) |
| 6 | Choose two weak points, add what is missing, train again, and prove it with a new exam | [episode-06-fix-weak-answers](episode-06-fix-weak-answers) |
| 7 | Join the notes with the model, make one GGUF file, and use it with Ollama and Python | [episode-07-run-it-with-ollama](episode-07-run-it-with-ollama) |
| 8 | The model reads, Python checks and calculates, and a person says yes | [episode-08-shop-order-app](episode-08-shop-order-app) |

## How to use this project

1. Click the green **Code** button on this page, choose **Download ZIP**, and open the ZIP file.
2. Open the folder of the episode that you are watching. Every folder has all files that you need for it.
3. Follow the steps in that folder's `README.md`.

You need a little Python, and a computer with Windows, Mac or Linux, or a free Google account for Google Colab.
Model files are not stored here, because they are large. You make them yourself in the course.

## Honest words

A trained model still makes mistakes. Always let a person check the orders. All shop orders here are made up by us.
There are no real customers in the data. Please never train with private messages without permission.
We tested everything on a Mac with an Apple chip. The commands for Windows and Linux come from the official guides.

## Licences

Our code and our made-up orders are free to use and change under the [MIT licence](LICENSE). The model that we train is
[Qwen2.5 0.5B Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) by the Qwen team. It has the
[Apache 2.0 licence](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE). If you share your trained
model, keep this licence and name the original model.
