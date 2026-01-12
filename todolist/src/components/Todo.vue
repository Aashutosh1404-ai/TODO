<template>
  <div
    class="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-cyan-50 p-8 relative overflow-hidden"
  >
    <div
      class="absolute -top-32 -left-32 w-96 h-96 bg-indigo-300/30 rounded-full blur-3xl"
    ></div>
    <div
      class="absolute -bottom-32 -right-32 w-96 h-96 bg-cyan-300/30 rounded-full blur-3xl"
    ></div>
    <div class="max-w-4xl mx-auto">
      <!-- Header -->
      <div class="flex items-center justify-between mb-8">
        <div>
          <h1
            class="text-5xl font-black tracking-tight bg-gradient-to-r from-indigo-600 to-cyan-500 bg-clip-text text-transparent"
          >
            Hey, {{ username }}
          </h1>
          <p class="text-gray-500 mt-1">Let's make this day productive</p>
        </div>
        <div class="flex items-center gap-4">
          <div class="text-right">
            <p class="text-sm text-gray-400">Good Morning</p>
            <p class="font-medium">{{ username }}</p>
          </div>
          <div class="w-12 h-12 rounded-full bg-gray-200 overflow-hidden">
            <img
              src="/incentius.jpeg"
              alt="profile"
              class="w-full h-full object-cover"
            />
          </div>
        </div>
      </div>

      <!-- Hero card -->
      <div
        class="bg-white rounded-3xl p-8 shadow-lg mb-8 flex items-center gap-6"
      >
        <div class="flex-1">
          <h2 class="text-3xl font-bold text-indigo-700 mb-1">Hurrah!</h2>
          <p class="text-indigo-600 font-semibold mb-4">You are almost there</p>
          <p class="text-sm text-gray-500 mb-4">
            {{ completed }} out of {{ totalTasks }} tasks are completed
          </p>
          <div class="w-full bg-gray-200 rounded-full h-3">
            <div
              class="h-3 rounded-full bg-indigo-600"
              :style="{ width: progress + '%' }"
            ></div>
          </div>
        </div>
        <!-- Quick Add Task -->
        <div class="relative mb-6">
          <div class="p-6 grid grid-cols-1 sm:grid-cols-4 gap-4 items-center">
            <!-- Task input (full width) -->
            <input
              v-model="task"
              type="text"
              placeholder="Enter a new task..."
              class="sm:col-span-3 rounded-xl border border-gray-200 bg-white/70 px-4 py-4 outline-none focus:ring-4 focus:ring-indigo-200 focus:border-indigo-400 transition"
            />

            <button
              @click="SubmitTask"
              class="sm:col-span-1 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 px-6 py-4 font-bold text-white shadow-lg hover:brightness-110 active:scale-95 transition"
            >
              Add Task
            </button>

            <!-- Date -->
            <input
              v-model="taskDate"
              type="date"
              class="sm:col-span-2 rounded-xl border border-gray-200 bg-white/70 px-4 py-3 outline-none focus:ring-4 focus:ring-indigo-200"
            />

            <!-- Category -->
            <div class="sm:col-span-2 relative">
              <input
                v-model="category"
                @input="filterCategories"
                placeholder="Category (type to search or create)"
                class="rounded-xl border border-gray-200 bg-white/70 px-4 py-3 w-full outline-none focus:ring-4 focus:ring-indigo-200"
              />

              <div
                v-if="filteredCategories.length"
                class="absolute w-full bg-white rounded-xl shadow mt-2 overflow-hidden z-50"
              >
                <div
                  v-for="c in filteredCategories"
                  :key="c"
                  @click="selectCategory(c)"
                  class="px-4 py-2 cursor-pointer hover:bg-indigo-50"
                >
                  {{ c }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Daily Progress Title -->
      <h3 class="text-2xl font-bold mb-4">Daily Progress</h3>

      <!-- Category grid (2x2) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
        <div
          v-for="cat in categories"
          :key="cat"
          class="bg-white rounded-xl p-6 shadow flex flex-col cursor-pointer"
          @click="openDaily(cat)"
        >
          <div class="flex items-center gap-4">
            <div class="relative">
              <svg viewBox="0 0 36 36" class="w-16 h-16">
                <path
                  stroke="#e6edf3"
                  stroke-width="3"
                  fill="none"
                  d="M18 2 a16 16 0 1 1 0 32 a16 16 0 1 1 0 -32"
                />
                <path
                  :stroke="color(cat)"
                  stroke-width="3"
                  fill="none"
                  :stroke-dasharray="percent(cat) + ',100'"
                  d="M18 2 a16 16 0 1 1 0 32 a16 16 0 1 1 0 -32"
                />
              </svg>
              <div
                class="absolute inset-0 flex items-center justify-center text-sm font-semibold"
              >
                {{ percent(cat) }}%
              </div>
            </div>
            <div class="flex-1">
              <div class="flex items-center gap-2">
                <h4 class="text-lg font-bold">{{ cat }}</h4>
                <span
                  class="w-3 h-3 rounded-full"
                  :style="{ backgroundColor: color(cat) }"
                ></span>
              </div>
              <p class="text-sm text-gray-500 mt-1">{{ total(cat) }} tasks</p>
            </div>
          </div>

          <div class="mt-4">
            <div class="w-full h-2 bg-gray-100 rounded-full">
              <div
                class="h-2 rounded-full"
                :style="{
                  width: percent(cat) + '%',
                  backgroundColor: color(cat),
                }"
              ></div>
            </div>
            <div
              class="flex items-center justify-between mt-2 text-xs text-gray-400"
            >
              <span>{{ done(cat) }} Completed</span>
              <span>{{ total(cat) - done(cat) }} left</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script>
import { useTasksStore } from "../stores/tasks";

export default {
  name: "TodoDashboard",

  data() {
    return {
      task: "",
      category: "",
      taskDate: new Date().toISOString().split("T")[0],

      // 🔥 SMART CATEGORY SYSTEM
      categories: JSON.parse(localStorage.getItem("categories")) || [
        "Personal",
        "Work",
        "Health",
        "Social",
      ],

      filteredCategories: [],
      store: null,
      username: "Aashutosh",
    };
  },

  computed: {
    totalTasks() {
      return (this.store?.tasks || []).length;
    },

    completed() {
      return (this.store?.tasks || []).filter((t) => t.status === "finished")
        .length;
    },

    progress() {
      return this.totalTasks
        ? Math.round((this.completed / this.totalTasks) * 100)
        : 0;
    },

    // Per-category totals
    categoryStats() {
      const stats = {};

      (this.store?.tasks || []).forEach((t) => {
        const cat = t.category;

        if (!stats[cat]) stats[cat] = { total: 0, done: 0 };

        stats[cat].total++;
        if (t.status === "finished") stats[cat].done++;
      });

      return stats;
    },
  },

  mounted() {
    this.store = useTasksStore();

    const uid = localStorage.getItem("user_id");
    const name =
      localStorage.getItem("username") || localStorage.getItem("name");

    if (name) this.username = name;
    if (uid) this.store.fetchTasks(uid);
  },

  methods: {
    openDaily(cat) {
      this.$router.push({
        name: "DailyTask",
        params: { category: cat },
      });
    },

    async SubmitTask() {
      const uid = localStorage.getItem("user_id");
      if (!uid || !this.task.trim() || !this.category.trim()) return;

      this.saveCategory(this.category);

      const ok = await this.store.addTask({
        user_id: uid,
        name: this.task,
        status: "To-Do",
        category: this.category,
        task_date: this.taskDate,
      });

      if (ok) {
        this.task = "";
        this.category = "";
      }
    },

    total(cat) {
      return this.categoryStats[cat]?.total || 0;
    },

    done(cat) {
      return this.categoryStats[cat]?.done || 0;
    },

    percent(cat) {
      const c = this.categoryStats[cat];
      return c ? Math.round((c.done / c.total) * 100) : 0;
    },

    color(cat) {
      // Auto-generate stable colors for any new category
      let hash = 0;
      for (let i = 0; i < cat.length; i++) {
        hash = cat.charCodeAt(i) + ((hash << 5) - hash);
      }
      return `hsl(${Math.abs(hash) % 360}, 70%, 50%)`;
    },

    filterCategories() {
      const q = this.category.toLowerCase();
      this.filteredCategories = this.categories.filter((c) =>
        c.toLowerCase().includes(q)
      );
    },

    selectCategory(cat) {
      this.category = cat;
      this.filteredCategories = [];
    },

    saveCategory(cat) {
      if (!this.categories.includes(cat)) {
        this.categories.push(cat);
        localStorage.setItem("categories", JSON.stringify(this.categories));
      }
    },
  },
};
</script>
