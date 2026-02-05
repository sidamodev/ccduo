<template>
  <div class="container mt-5">
    <h2>사용자 설정</h2>
    <ul class="nav nav-tabs" id="userSettingsTab" role="tablist">
      <li class="nav-item" role="presentation">
        <button
          class="nav-link active"
          id="profile-tab"
          data-bs-toggle="tab"
          data-bs-target="#profile"
          type="button"
          role="tab"
          aria-controls="profile"
          aria-selected="true"
        >
          프로필
        </button>
      </li>
      <li class="nav-item" role="presentation">
        <button
          class="nav-link"
          id="edit-tab"
          data-bs-toggle="tab"
          data-bs-target="#edit"
          type="button"
          role="tab"
          aria-controls="edit"
          aria-selected="false"
        >
          프로필 편집
        </button>
      </li>
      <li class="nav-item" role="presentation">
        <button
          class="nav-link"
          id="password-tab"
          data-bs-toggle="tab"
          data-bs-target="#password"
          type="button"
          role="tab"
          aria-controls="password"
          aria-selected="false"
        >
          비밀번호 변경
        </button>
      </li>
    </ul>
    <div class="tab-content" id="userSettingsTabContent">
      <div
        class="tab-pane fade show active"
        id="profile"
        role="tabpanel"
        aria-labelledby="profile-tab"
      >
        <UserProfileTab />
      </div>
      <div class="tab-pane fade" id="edit" role="tabpanel" aria-labelledby="edit-tab">
        <UserProfileEditTab />
      </div>
      <div class="tab-pane fade" id="password" role="tabpanel" aria-labelledby="password-tab">
        <PasswordChangeTab />
      </div>
    </div>
  </div>
</template>

<script setup>
import UserProfileTab from '@/components/features/auth/UserProfileTab.vue'
import UserProfileEditTab from '@/components/features/auth/UserProfileEditTab.vue'
import PasswordChangeTab from '@/components/features/auth/PasswordChangeTab.vue'
</script>

<style scoped></style>
