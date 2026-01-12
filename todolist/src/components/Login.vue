<template>
  <div
    class="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-300 via-white to-cyan-300"
  >
    <!-- Blurred background blobs -->
    <div
      class="absolute w-96 h-96 bg-indigo-300/30 rounded-full blur-3xl"
    ></div>
    <div class="absolute w-96 h-96 bg-cyan-300/30 rounded-full blur-3xl"></div>

    <!-- Login Card -->
    <div
      class="w-full max-w-md rounded-3xl p-8 bg-cyan/300 backdrop-blur-xl shadow-2xl"
    >
      <div class="flex items-center gap-4 mb-8">
        <div
          class="w-12 h-12 rounded-xl bg-gradient-to-br from-indigo-600 to-cyan-400 flex items-center justify-center"
        >
          <img
            src="/incentius.jpeg"
            class="w-10 h-10 rounded-md object-cover"
          />
        </div>

        <div>
          <h2 class="text-2xl font-black text-gray-900 tracking-tight">
            Welcome to Incentius
          </h2>
          <p class="text-sm text-gray-500">Organize your work smarter</p>
        </div>
      </div>

      <form @submit.prevent="login" class="space-y-4">
        <!-- Username -->
        <div>
          <label class="text-sm font-medium text-grey-600">Username</label>
          <div class="mt-1 relative">
            <input
              v-model="username"
              type="text"
              placeholder="Username"
              class="w-full rounded-xl border border-gray-200 bg-white/70 px-4 py-3 text-sm outline-none"
            />
          </div>
        </div>

        <!-- Password -->
        <div>
          <label class="text-sm font-medium text-gray-600">Password</label>
          <div class="mt-1 relative">
            <input
              v-model="password"
              :type="showPassword ? 'text' : 'password'"
              placeholder="Enter your password"
              class="w-full px-4 py-2 border rounded-lg"
            />

            <button
              type="button"
              @click="showPassword = !showPassword"
              class="absolute right-3 top-3 font-bold text-gray-400 hover:text-red-500"
            >
              {{ showPassword ? "Hide" : "Show" }}
            </button>
          </div>
        </div>

        <!-- Error -->
        <div v-if="error" class="text-sm text-red-600 bg-red-50 p-2 rounded">
          {{ error }}
        </div>

        <!-- Submit -->
        <button
          type="submit"
          :disabled="loading"
          class="w-full rounded-xl bg-gradient-to-r from-indigo-300 to-cyan-300 py-3 font-bold text-white shadow-lg hover:brightness"
        >
          {{ loading ? "Signing in..." : "Sign in" }}
        </button>

        <p class="text-center text-xs text-gray-400">
          By signing in you agree to the terms of service.
        </p>
      </form>
    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  name: "LoginPage",

  data() {
    return {
      username: "",
      password: "",
      showPassword: false,
      loading: false,
      error: "",
    };
  },

  methods: {
    async login() {
      this.error = "";
      this.loading = true;

      try {
        const res = await axios.post("/login", {
          username: this.username,
          password: this.password,
        });
        console.log(res.data.username);
        if (res.data.success) {
          localStorage.setItem("isAuthenticated", "true");
          localStorage.setItem("user_id", res.data.user_id);
          localStorage.setItem("username", res.data.username);
          this.$router.push("/todo");
        } else {
          this.error = "Invalid username or password.";
        }
      } catch (err) {
        this.error = "An error occurred.";
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>
