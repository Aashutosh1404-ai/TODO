const { defineConfig } = require("@vue/cli-service");

module.exports = defineConfig({
  transpileDependencies: true,
  devServer: {
    port: 8080, // ✅ THIS IS CORRECT PLACE

    proxy: {
      "^/tasks": {
        target: "http://localhost:5000",
        changeOrigin: true,
      },
      "^/login": {
        target: "http://localhost:5000",
        changeOrigin: true,
      },
    },
  },
});
