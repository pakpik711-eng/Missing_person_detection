/**
 * Metro configuration for React Native
 * This config uses polling as a fallback if file watcher limit is reached
 */
const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

// If you're getting ENOSPC errors, uncomment the following to use polling instead:
// config.watcher = {
//   usePolling: true,
//   interval: 1000,
// };

module.exports = config;

