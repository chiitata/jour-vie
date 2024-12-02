"use strict";

// ここから画像のプレビュー機能
function main() {
  const input = document.getElementById("id_thumbnail");
  const figure = document.getElementById("figure");
  const figureImage = document.getElementById("figureImage");

  input.addEventListener("change", (event) => {
    const [file] = event.target.files;
    const deleteBtn = document.getElementById("deletebtn");
    const image_delete = document.getElementById("deleteimage");
    deleteBtn.style.display = "block";
    deleteBtn.addEventListener("click", function () {
      deleteBtn.style.display = "none";
      figure.style.display = "none";
      document.getElementById("figureImage").src = "";
    });

    if (file) {
      figureImage.setAttribute("src", URL.createObjectURL(file));
      figure.style.display = "block";
    } else {
      figure.style.display = "none";
    }
  });
}
main();

// ここからプレビューした画像の削除

// ここから動画のサムネイルを自動生成
document.getElementById("id_video_path").addEventListener("change", function (event) {
  const file = event.target.files[0];

  if (!file || !file.type.startsWith("video/")) {
    alert("Please select a valid video file.");
    return;
  }

  const fileReader = new FileReader();

  fileReader.onload = function () {
    const blob = new Blob([fileReader.result], {type: file.type});
    const url = URL.createObjectURL(blob);
    const video = document.createElement("video");
    const thumbnailFrame = 0;
    const retryCount = 10;
    let currentCount = 0;

    const snapImage = () => {
      const canvas = document.createElement("canvas");
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      canvas.getContext("2d").drawImage(video, 0, 0, canvas.width, canvas.height);

      const image = canvas.toDataURL("image/png");
      const success = image.length > 100000;

      if (success) {
        const img = document.querySelector(".thumbnail");
        img.src = image;
        setTimeout(() => URL.revokeObjectURL(url), 2000);
      } else {
        currentCount++;
      }

      return success;
    };

    const timeupdate = () => {
      if (snapImage()) {
        cleanup();
      } else if (currentCount >= retryCount) {
        console.error("Failed to generate thumbnail");
        cleanup();
      }
    };

    const cleanup = () => {
      video.removeEventListener("timeupdate", timeupdate);
      video.pause();
    };

    video.addEventListener("canplay", () => {
      video.currentTime = Math.min(thumbnailFrame, video.duration / 2);
    });

    video.addEventListener("timeupdate", timeupdate);

    video.preload = "metadata";
    video.muted = true;
    video.playsInline = true;
    video.src = url;
    video.play();
  };

  fileReader.readAsArrayBuffer(file);
});

// ここからタグの追加
document.addEventListener("DOMContentLoaded", function () {
  const tagInput = document.getElementById("tag-input");
  const addTagBtn = document.getElementById("add-tag-btn");
  const tagList = document.getElementById("tag-list");

  addTagBtn.addEventListener("click", function () {
    const tagName = tagInput.value.trim();
    if (tagName) {
      // Create hidden input for form submission
      const input = document.createElement("input");
      input.type = "hidden";
      input.name = "tags";
      input.value = tagName;

      // Create tag element
      const tag = document.createElement("div");
      tag.className = "tag";
      tag.textContent = tagName;

      // Add delete button
      const deleteBtn = document.createElement("button");
      deleteBtn.textContent = "✖";
      deleteBtn.addEventListener("click", function () {
        tag.remove(); // Remove the tag
        input.remove(); // Remove the hidden input
      });

      tag.appendChild(deleteBtn);
      tagList.appendChild(tag);
      tagList.appendChild(input);

      // Clear input
      tagInput.value = "";
    }
  });
});
