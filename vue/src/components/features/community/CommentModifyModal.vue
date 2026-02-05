<template>
  <div
    class="modal fade"
    id="commentModifyModal"
    tabindex="-1"
    aria-labelledby="commentModifyModalLabel"
    aria-hidden="true"
  >
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title" id="commentModifyModalLabel">댓글 수정</h5>
          <button
            type="button"
            class="btn-close"
            data-bs-dismiss="modal"
            aria-label="Close"
          ></button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="modifyComment">
            <div class="mb-3">
              <label for="commentContent" class="form-label">댓글 내용</label>
              <textarea
                class="form-control"
                id="commentContent"
                rows="3"
                v-model="commentContent"
              ></textarea>
            </div>
            <button type="submit" class="btn btn-primary">수정</button>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const props = defineProps({
  commentId: Number,
  initialContent: String
})

const emit = defineEmits(['commentModified'])

const commentContent = ref(props.initialContent)

const modifyComment = () => {
  // Assuming API call to modify comment
  axios
    .put(`/api/comments/${props.commentId}`, { content: commentContent.value })
    .then(() => {
      emit('commentModified', commentContent.value)
      // Close modal, perhaps using Bootstrap JS or emit to parent
    })
    .catch((error) => console.error(error))
}
</script>

<style scoped>
/* Modal styles */
</style>
