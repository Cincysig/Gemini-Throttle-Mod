// Minimal z-buffer triangle rasterizer for CAD renders.
// Vertices are already in screen space: x, y in pixels, z = depth (smaller = nearer).
#include <math.h>
#include <stdint.h>

void raster(int ntri, const float *sx, const float *sy, const float *sz,
            const float *col /* ntri*3, 0..1 */, const float *nrm /* ntri*3 */,
            const int32_t *oid, int W, int H,
            float *zbuf, float *cbuf /* W*H*3 */, float *nbuf /* W*H*3 */, int32_t *ibuf)
{
    for (int t = 0; t < ntri; t++) {
        float x0 = sx[3*t], x1 = sx[3*t+1], x2 = sx[3*t+2];
        float y0 = sy[3*t], y1 = sy[3*t+1], y2 = sy[3*t+2];
        float z0 = sz[3*t], z1 = sz[3*t+1], z2 = sz[3*t+2];
        float area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
        if (fabsf(area) < 1e-9f) continue;
        int minx = (int)floorf(fminf(x0, fminf(x1, x2)));
        int maxx = (int)ceilf(fmaxf(x0, fmaxf(x1, x2)));
        int miny = (int)floorf(fminf(y0, fminf(y1, y2)));
        int maxy = (int)ceilf(fmaxf(y0, fmaxf(y1, y2)));
        if (minx < 0) minx = 0;
        if (miny < 0) miny = 0;
        if (maxx > W - 1) maxx = W - 1;
        if (maxy > H - 1) maxy = H - 1;
        float inv = 1.0f / area;
        for (int py = miny; py <= maxy; py++) {
            float fy = py + 0.5f;
            for (int px = minx; px <= maxx; px++) {
                float fx = px + 0.5f;
                float w0 = ((x1 - fx) * (y2 - fy) - (x2 - fx) * (y1 - fy)) * inv;
                float w1 = ((x2 - fx) * (y0 - fy) - (x0 - fx) * (y2 - fy)) * inv;
                float w2 = 1.0f - w0 - w1;
                if (w0 < -1e-5f || w1 < -1e-5f || w2 < -1e-5f) continue;
                float z = w0 * z0 + w1 * z1 + w2 * z2;
                int k = py * W + px;
                if (z < zbuf[k]) {
                    zbuf[k] = z;
                    cbuf[3*k] = col[3*t]; cbuf[3*k+1] = col[3*t+1]; cbuf[3*k+2] = col[3*t+2];
                    nbuf[3*k] = nrm[3*t]; nbuf[3*k+1] = nrm[3*t+1]; nbuf[3*k+2] = nrm[3*t+2];
                    ibuf[k] = oid[t];
                }
            }
        }
    }
}
