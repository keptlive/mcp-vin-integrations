module.exports = {
  uiHost: '127.0.0.1',
  uiPort: 1886,
  httpAdminRoot: '/editor',
  flowFile: require('path').resolve(__dirname, '../node-red/vehicle-research.json'),
  logging: {console: {level: 'info', metrics: false, audit: false}},
  editorTheme: {tours: false},
};
