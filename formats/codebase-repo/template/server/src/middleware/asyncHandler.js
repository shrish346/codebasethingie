// Express 4 does not forward rejected promises to the error handler,
// so async route handlers are wrapped with this helper.
module.exports = function asyncHandler(handler) {
  return (req, res, next) => {
    Promise.resolve(handler(req, res, next)).catch(next);
  };
};
