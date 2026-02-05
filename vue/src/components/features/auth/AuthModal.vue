<template>
  <div
    class="modal fade"
    data-bs-theme="light"
    id="authModal"
    tabindex="-1"
    aria-labelledby="authModalLabel"
    aria-hidden="true"
    ref="modalRef"
  >
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header justify-content-center border-0">
          <h1 class="modal-title fs-5 text-center w-100 ms-4" id="authModalLabel">TheMovie</h1>
          <button type="button" class="btn" data-bs-dismiss="modal" aria-label="Close">
            <i class="fa-solid fa-xmark"></i>
          </button>
        </div>

        <div class="modal-body m-5 mt-3 justify-content-center">
          <div class="user-selection">
            <div class="d-flex justify-content-around">
              <a
                @click="modalSelection = 'register'"
                class="hover-underline-animation underline-selected fs-5 px-3 fw-bold modal-selected"
                :style="`color: ${modalSelection === 'register' ? 'black' : 'gray'}`"
                >SignUp
                <div v-if="modalSelection === 'register'" class="underline"></div>
              </a>
              <a
                @click="modalSelection = 'login'"
                class="hover-underline-animation fs-5 px-3 fw-bold"
                :style="`color: ${modalSelection === 'login' ? 'black' : 'gray'}`"
                >Login
                <div v-if="modalSelection === 'login'" class="underline"></div>
              </a>
            </div>
            <hr class="mt-0" />
          </div>

          <div v-show="modalSelection === 'login'" class="login-form">
            <p class="text-center">돌아오신 것을 환영합니다!</p>
            <ul v-if="loginErrors.length" class="alert alert-danger" role="alert">
              <li class="error-message fst-italic" v-for="error in loginErrors" :key="error">
                {{ error }}
              </li>
            </ul>
            <form class="mt-3" @submit.prevent="userLogin" ref="loginForm">
              <label for="loginUserName fw-bold">User</label>
              <input
                required
                class="form-control mb-2"
                type="text"
                name="loginUserName"
                id="loginUserName"
              />
              <label for="password fw-bold">Password</label>
              <input
                required
                class="form-control mb-2"
                type="password"
                name="password"
                id="password"
              />
              <button type="submit" class="mt-2 btn btn-secondary w-100">Sign in</button>
            </form>
          </div>

          <div v-show="modalSelection === 'register'">
            <p class="text-center">회원으로 가입하여 평점, 리뷰, 영화 정보를<br />찾아보세요!</p>
            <ul v-if="registerErrors.length" class="alert alert-danger" role="alert">
              <li class="error-message fst-italic" v-for="error in registerErrors" :key="error">
                {{ error }}
              </li>
            </ul>
            <form class="mt-3" @submit.prevent="userRegister" ref="registerForm">
              <label for="registerUserName fw-bold">User</label>
              <input
                required
                class="form-control mb-2"
                type="text"
                name="registerUserName"
                id="registerUserName"
              />
              <label for="password1 fw-bold">Password</label>
              <input
                required
                class="form-control mb-2"
                type="password"
                name="password1"
                id="password1"
              />
              <label for="password2 fw-bold">Password Confirmation</label>
              <input
                required
                class="form-control mb-2"
                type="password"
                name="password2"
                id="password2"
              />
              <label for="nickname fw-bold">Nickname</label>
              <input required class="form-control mb-2" type="text" name="nickname" id="nickname" />
              <button type="submit" class="mt-2 btn btn-secondary w-100">Register</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { Modal } from 'bootstrap'
import { useAuthStore } from '@/stores/auth'

const store = useAuthStore()
const modalSelection = ref('login')
let ModalObj = null

const modalRef = ref(null)
const loginForm = ref(null)
const registerForm = ref(null)
const loginErrors = ref([])
const registerErrors = ref([])

onMounted(() => {
  ModalObj = new Modal(modalRef.value)
  modalRef.value.addEventListener('hide.bs.modal', () => {
    loginErrors.value = []
    registerErrors.value = []
    loginForm.value.reset()
    registerForm.value.reset()
  })
})

const userLogin = () => {
  const loginFormData = new FormData(loginForm.value)
  store
    .logIn(loginFormData)
    .then(() => {
      ModalObj.hide()
    })
    .catch((error) => {
      loginErrors.value = Object.values(error.response.data)[0]
    })
}

const userRegister = () => {
  const registerFormData = new FormData(registerForm.value)
  store
    .signUp(registerFormData)
    .then(() => {
      ModalObj.hide()
    })
    .catch((error) => {
      registerErrors.value = Object.values(error.response.data)[0]
    })
}
</script>

<style scoped>
label {
  font-size: small;
  font-weight: bold;
}

.hover-underline-animation {
  text-decoration: none;
  display: inline-block;
  position: relative;
  /* color: gray; */
}

.hover-underline-animation:hover {
  color: black !important;
}

.underline {
  position: absolute;
  width: 100%;
  height: 2px;
  bottom: 0;
  left: 0;
  background-color: #000;
}

.hover-underline-animation::after {
  content: '';
  position: absolute;
  width: 100%;
  transform: scaleX(0);
  height: 2px;
  bottom: 0;
  left: 0;
  background-color: #000;
  transform-origin: bottom right;
  transition: transform 0.3s ease-out;
}

.hover-underline-animation:hover::after {
  transform: scaleX(1);
  transform-origin: bottom left;
}

.error-message {
  list-style: none;
  font-size: small;
}
</style>
